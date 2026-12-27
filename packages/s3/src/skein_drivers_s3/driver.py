"""`S3Files`: the `files` contract for `s3://bucket/key` (docs/s3.md). A path that is not
such an address is a local file, as with `LocalFiles`."""

from __future__ import annotations

import builtins
import io
import re
import uuid
from collections.abc import Callable, Iterator
from pathlib import Path
from typing import IO, Any, cast

from botocore import exceptions as aws
from skein import setting
from skein.sdk.driver import DriverError, ProbeRow

from skein_drivers_files import RowWriter
from skein_drivers_files.formats import FormatError, ItemWriter, write_all
from skein_drivers_files.indexing import Indexed, index_lines
from skein_drivers_files.local import LocalFiles, _fail
from skein_drivers_s3.client import (
    ETAG,
    SCHEME,
    VERSION,
    S3Config,
    errors,
    fail,
    make_client,
    split,
)
from skein_drivers_s3.objects import Head, S3Object, Upload

CLIENT_SETTINGS = (
    "endpoint_url",
    "region",
    "addressing_style",
    "checksums",
    "timeout_s",
    "access_key_id",
    "secret_access_key",
    "session_token",
)
NO_SUCH_ETAG = '"00000000000000000000000000000000"'


class S3Files(LocalFiles):
    """Objects of AWS S3, or of a store that is compatible with it."""

    class Config(S3Config):
        """The settings (docs/s3.md · Settings)."""

    config: Config  # the core sets it before a capability runs

    def __init__(self) -> None:
        super().__init__()
        self._made: Any = None
        self._ways: dict[str, str] = {}  # bucket -> how its objects are pinned

    def _store(self) -> dict[str, Any]:
        """The settings of the client."""
        return {name: getattr(self.config, name, "") for name in CLIENT_SETTINGS}

    @property
    def client(self) -> Any:
        if self._made is None:
            self._made = make_client(self._store())
        return self._made

    # ---- reading: the files driver reads an `S3Object` like a path ------------------------

    def _resolve(self, path: str) -> Path:
        if not path.startswith(SCHEME):
            return super()._resolve(path)
        split(path)
        # it has the methods of `Path` that the files driver uses to read, and no others
        return cast(Path, S3Object(self.client, path))

    def _format(self, path: str, format: str) -> str:
        if path.startswith(SCHEME):
            path = S3Object(None, path).plain
        return super()._format(path, format)

    def list(self, pattern: str) -> builtins.list[str]:
        if not pattern.startswith(SCHEME):
            return super().list(pattern)
        bucket, key = split(pattern)
        self._debug(op="list", path=pattern)
        try:
            fits = re.compile(_translate(key), re.DOTALL)
        except re.error as error:
            raise DriverError(
                f"{pattern}: not a usable pattern: {error}", kind="invalid_request"
            ) from None
        prefix = re.split(r"[*?\[]", key, maxsplit=1)[0]
        found: builtins.list[str] = []
        with errors(pattern):
            pages = self.client.get_paginator("list_objects_v2")
            for page in pages.paginate(Bucket=bucket, Prefix=prefix):
                for item in page.get("Contents", ()):
                    name = str(item["Key"])
                    if not name.endswith("/") and fits.fullmatch(name):
                        found.append(f"{SCHEME}{bucket}/{name}")
        return sorted(found)

    # ---- writing --------------------------------------------------------------------------

    def write(self, path: str, data: Any, format: str = "") -> str:
        if not path.startswith(SCHEME):
            return super().write(path, data, format)
        kind = self._format(path, format)
        upload, text = self._upload(path)
        try:
            write_all(kind, data, text)
            text.flush()
            upload.finish()
        except (FormatError, UnicodeError) as error:
            raise _fail(error, path) from None
        finally:
            upload.close()
        self._written(path, kind, len(data) if isinstance(data, builtins.list) else 0, upload.size)
        return path

    def writer(self, path: str, format: str = "") -> RowWriter:
        if not path.startswith(SCHEME):
            return super().writer(path, format)
        kind = self._format(path, format)
        self._debug(op="writer", path=path, format=kind)
        return S3RowWriter(self, path, kind)

    def _upload(self, path: str) -> tuple[Upload, IO[str]]:
        split(path)
        if VERSION in path or ETAG in path:
            raise DriverError(
                f"{path}: an address with {VERSION} or {ETAG} means one content of an object "
                "and cannot be written",
                kind="invalid_request",
            )
        upload = Upload(S3Object(self.client, path), self.config.multipart_chunk_mb << 20)
        buffer = cast(io.BufferedWriter, upload)  # it takes every byte it is given
        text = io.TextIOWrapper(buffer, self.config.encoding, newline="\n")
        return upload, text

    # ---- large sources --------------------------------------------------------------------

    def index(self, path: str, out_dir: str, format: str = "", at: str = "item") -> dict[str, Any]:
        if out_dir.startswith(SCHEME):
            raise DriverError(
                f"{out_dir}: index writes into a local folder, the one of the step",
                kind="invalid_request",
            )
        source = self._resolve(path)
        if isinstance(source, S3Object) and not source.pinned:  # one content for every request
            head = source.head()
            way = self._way(source, head)
            path = source.uri + (f"{VERSION}{head.version}" if head.version else "")
            if not head.version and way != "copy":
                path = f"{source.uri}{ETAG}{head.etag}"
        return super().index(path, out_dir, format, at)

    def _way(self, source: S3Object, head: Head) -> str:
        """How the objects of this bucket stay the same during a run: `version`, `etag` or
        `copy`. Decided once for each bucket, and logged."""
        bucket = source.address["Bucket"]
        if bucket not in self._ways:
            way = "version" if head.version else "etag"
            if way == "etag" and not self._keeps_if_match(source):
                way = "copy"
            self._ways[bucket] = way
            if self.log is not None:
                self.log.info("s3 pinning", bucket=bucket, way=way)
        elif self._ways[bucket] == "version" and not head.version:
            return "etag"  # an object from before the bucket kept versions
        return self._ways[bucket]

    @staticmethod
    def _keeps_if_match(source: S3Object) -> bool:
        """Whether the store refuses a read with an ETag that is not the object's."""
        try:
            source.client.get_object(**source.address, IfMatch=NO_SUCH_ETAG)["Body"].close()
        except aws.ClientError as error:
            status = error.response.get("ResponseMetadata", {}).get("HTTPStatusCode")
            if status == 412:
                return True
            if status in (400, 501):  # the store does not know the condition
                return False
            raise fail(error, source.uri) from None
        except aws.BotoCoreError as error:
            raise fail(error, source.uri) from None
        return False

    def _copies(self, source: Path) -> bool:
        if isinstance(source, S3Object):
            return not source.pinned
        return super()._copies(source)

    def _index_snapshot(
        self, source: Path, kind: str, idx: IO[bytes], target: Path
    ) -> tuple[Indexed, bool]:
        if not isinstance(source, S3Object):
            return super()._index_snapshot(source, kind, idx, target)
        with target.open("wb") as copy:
            return index_lines(cast(Path, source), kind, idx, copy), False

    def _unchanged(self, source: Path, size: int, mtime_ns: int) -> None:
        if isinstance(source, S3Object) and source.pinned:
            return  # every request asks for this content, or fails
        super()._unchanged(source, size, mtime_ns)

    def _until(self, source: Path, stop: int) -> Path:
        return cast(Path, source.until(stop)) if isinstance(source, S3Object) else source

    # ---- the probe ------------------------------------------------------------------------

    def probe(self) -> builtins.list[ProbeRow]:
        """What the store can do. It writes one small object into `probe_bucket` and removes
        it again."""
        bucket = self.config.probe_bucket
        if not bucket:
            raise DriverError("probe needs the setting probe_bucket", kind="invalid_request")
        source = S3Object(self.client, f"{SCHEME}{bucket}/skein-probe-{uuid.uuid4().hex}")
        address = source.address
        versions: builtins.list[str] = []

        def put(client: Any) -> bool:
            versions.append(client.put_object(**address, Body=b"probe").get("VersionId") or "")
            return True

        def styled(style: str) -> bool:
            client = make_client({**self._store(), "addressing_style": style})
            return bool(client.head_object(**address))

        tries: dict[str, Callable[[], bool]] = {
            "versioning": lambda: versions[0] not in ("", "null"),
            "if-match": lambda: self._keeps_if_match(source),
            "addressing path": lambda: styled("path"),
            "addressing virtual": lambda: styled("virtual"),
            "checksums when_supported": lambda: put(
                make_client({**self._store(), "checksums": "when_supported"})
            ),
        }
        rows = []
        with errors(source.uri):
            put(self.client)
        try:
            for name, attempt in tries.items():
                try:
                    with errors(bucket):
                        rows.append(ProbeRow(name, attempt()))
                except DriverError as error:
                    rows.append(ProbeRow(name, False, error_kind=error.kind, detail=error.message))
        finally:
            for version in versions:
                which = {"VersionId": version} if version else {}
                with errors(source.uri):
                    self.client.delete_object(**address, **which)
        return rows


class S3TemporaryFiles(S3Files):
    """The same with temporary keys, which need a session token too."""

    class Config(S3Files.Config):
        """The settings (docs/s3.md · Settings)."""

        session_token: str = setting(secret=True, doc="The token that belongs to the keys.")

    config: Config


class S3RowWriter(RowWriter):
    """Writes into an upload; `close` makes the object."""

    def __init__(self, owner: S3Files, shown: str, format: str) -> None:
        super().__init__()
        self._owner, self._shown, self._format = owner, shown, format
        self._upload, self._text = owner._upload(shown)
        self._done = False
        try:
            self._items = ItemWriter(format, self._text)
        except FormatError as error:
            self._upload.close()
            raise _fail(error, shown) from None

    def write(self, item: Any) -> None:
        if self._done:
            raise DriverError(f"{self._shown}: the writer is closed", kind="invalid_request")
        try:
            self._items.write(item)
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, self._shown) from None
        self.count = self._items.count

    def close(self) -> None:
        if self._done:
            return
        self._done = True
        try:
            self._items.finish()
            self._text.flush()
            self._upload.finish()
        except (OSError, FormatError, UnicodeError) as error:
            raise _fail(error, self._shown) from None
        finally:
            self.abort()
        self._owner._written(self._shown, self._format, self.count, self._upload.size)

    def abort(self) -> None:
        self._done = True
        self._items.discard()
        self._upload.close()


def _translate(pattern: str) -> str:
    """The regular expression of a glob: `**` is any depth, `*` and `?` stay in one folder."""
    parts = []
    for token in _tokens(pattern):
        if token == "**/":
            parts.append("(?:.*/)?")
        elif token == "**":
            parts.append(".*")
        elif token == "*":
            parts.append("[^/]*")
        elif token == "?":
            parts.append("[^/]")
        elif len(token) > 1 and token.startswith("["):
            parts.append(_class(token[1:-1]))
        else:
            parts.append(re.escape(token))
    return "".join(parts)


def _class(inside: str) -> str:
    """One character of a set, as `fnmatch` reads it, and never `/`."""
    inside = re.sub(r"([\[&~|])", r"\\\1", inside.replace("\\", "\\\\"))
    if inside.startswith("!"):
        inside = "^" + inside[1:]
    elif inside.startswith("^"):
        inside = "\\" + inside
    return f"(?!/)[{inside}]"


def _tokens(pattern: str) -> Iterator[str]:
    sets = r"\[(?:![^\]]|!\]|\]|[^\]!])[^\]]*\]"  # `]` first is a member of the set
    for found in re.finditer(rf"\*\*/|\*\*|\*|\?|{sets}|.", pattern, re.DOTALL):
        yield found.group()
