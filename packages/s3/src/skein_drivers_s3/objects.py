"""An object of a store that reads like a file, and an upload that writes like one."""

from __future__ import annotations

import io
from dataclasses import dataclass, replace
from pathlib import PurePosixPath
from typing import IO, Any

from skein.sdk.driver import DriverError

from skein_drivers_files.indexing import BLOCK
from skein_drivers_s3.client import ETAG, VERSION, errors, split

MAX_PARTS = 10_000  # of one upload, in S3


@dataclass(frozen=True)
class Stat:
    """What `Path.stat` gives, as far as the files driver uses it."""

    st_size: int
    st_mtime_ns: int


@dataclass(frozen=True)
class Head:
    """What the store says about an object."""

    size: int
    mtime_ns: int
    etag: str
    version: str  # empty when the bucket keeps no versions


@dataclass(frozen=True)
class S3Object:
    """The part of `pathlib.Path` that the files driver uses to read a file. The first request
    fixes the content: every later read is of the same version, or fails."""

    client: Any
    uri: str  # as given, with the content that is meant when there is one
    stop: int | None = None  # nothing after this byte will be read

    @property
    def plain(self) -> str:
        """The address without the content that is meant."""
        for mark in (VERSION, ETAG):
            head, found, _ = self.uri.rpartition(mark)
            if found:
                return head
        return self.uri

    @property
    def pinned(self) -> dict[str, str]:
        """The parameters of a request that ask for the content that is meant."""
        for mark, name in ((VERSION, "VersionId"), (ETAG, "IfMatch")):
            _, found, value = self.uri.rpartition(mark)
            if found:
                return {name: value}
        return {}

    @property
    def address(self) -> dict[str, str]:
        bucket, key = split(self.plain)
        return {"Bucket": bucket, "Key": key}

    @property
    def name(self) -> str:
        return PurePosixPath(self.plain).name

    @property
    def stem(self) -> str:
        return PurePosixPath(self.plain).stem

    def until(self, stop: int) -> S3Object:
        return replace(self, stop=stop)

    def head(self) -> Head:
        with errors(self.uri):
            found = self.client.head_object(**self.address, **self.pinned)
        version = str(found.get("VersionId") or "")
        return Head(
            size=int(found["ContentLength"]),
            mtime_ns=int(found["LastModified"].timestamp()) * 1_000_000_000,
            etag=str(found.get("ETag") or ""),
            version="" if version == "null" else version,  # "null": it can be overwritten
        )

    def stat(self) -> Stat:
        head = self.head()
        return Stat(head.size, head.mtime_ns)

    def is_file(self) -> bool:
        try:
            self.head()
        except DriverError as error:
            if error.message.endswith(("no such object", "no such bucket")):
                return False
            raise
        return True

    def open(
        self,
        mode: str = "r",
        buffering: int = -1,
        encoding: str | None = None,
        newline: str | None = None,
    ) -> IO[Any]:
        raw = S3Reader(self)
        if buffering == 0:
            return raw  # type: ignore[return-value]
        binary = io.BufferedReader(raw, BLOCK)
        return binary if "b" in mode else io.TextIOWrapper(binary, encoding, newline=newline)

    def read_bytes(self) -> bytes:
        with self.open("rb") as stream:
            data: bytes = stream.read()
        return data


class S3Reader(io.RawIOBase):
    """The bytes of an object. A `seek` starts a new ranged request at the next read."""

    def __init__(self, source: S3Object) -> None:
        self._source = source
        self._pin = source.pinned
        self._stop = source.stop
        self._position = 0
        self._body: Any = None

    def _connect(self) -> None:
        if self._stop is None or not self._pin:
            head = self._source.head()  # the size, and the content every read must have
            self._stop = head.size if self._stop is None else min(self._stop, head.size)
            self._pin = self._pin or _pin(head)
        if self._position < self._stop:
            span = f"bytes={self._position}-{self._stop - 1}"
            found = self._source.client.get_object(**self._source.address, **self._pin, Range=span)
            self._check(found, self._stop)
            self._body = found["Body"]

    def _check(self, found: dict[str, Any], stop: int) -> None:
        """The answer to a range is that range. A store that ignores the range is fine only
        when the whole object is what was asked."""
        given = str(found.get("ContentRange") or "")
        if given:
            right = given.startswith(f"bytes {self._position}-{stop - 1}/")
        else:
            right = self._position == 0 and found.get("ContentLength") == stop
        if not right:
            found["Body"].close()
            raise self._other_bytes()

    def _other_bytes(self) -> DriverError:
        return DriverError(
            f"{self._source.uri}: the store did not answer with the bytes that were asked",
            kind="unavailable",
        )

    def readinto(self, buffer: Any) -> int:
        with errors(self._source.uri):
            if self._body is None:
                self._connect()
            data = self._body.read(len(buffer)) if self._body is not None else b""
        short = self._stop is not None and self._position < self._stop
        if short and not data and len(buffer) and self._body is not None:
            raise self._other_bytes()  # it ended before the range did
        buffer[: len(data)] = data
        self._position += len(data)
        return len(data)

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def tell(self) -> int:
        return self._position

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_END:
            raise io.UnsupportedOperation("an object is read from its start")
        target = offset + (self._position if whence == io.SEEK_CUR else 0)
        if target != self._position:
            self._release()
            self._position = target
        return target

    def _release(self) -> None:
        if self._body is not None:
            self._body.close()
            self._body = None

    def close(self) -> None:
        if not self.closed:
            self._release()
        super().close()


def _pin(head: Head) -> dict[str, str]:
    return {"VersionId": head.version} if head.version else {"IfMatch": head.etag}


class Upload(io.RawIOBase):
    """Bytes on their way to an object: one request when they fit into a part, else an upload
    in parts. The object is there only after `finish`; without it nothing is left."""

    def __init__(self, target: S3Object, part_size: int) -> None:
        self._target, self._part_size = target, part_size
        self._waiting = bytearray()
        self._id = ""
        self._parts: list[dict[str, Any]] = []
        self.size = 0

    def writable(self) -> bool:
        return True

    def write(self, data: Any) -> int:
        self._waiting += data
        self.size += len(data)
        while len(self._waiting) > self._part_size:
            self._send(bytes(self._waiting[: self._part_size]))
            del self._waiting[: self._part_size]
        return len(data)

    def _send(self, part: bytes) -> None:
        client, address = self._target.client, self._target.address
        number = len(self._parts) + 1
        if number > MAX_PARTS:
            raise DriverError(
                f"{self._target.uri}: more than {MAX_PARTS} parts: raise multipart_chunk_mb",
                kind="invalid_request",
            )
        with errors(self._target.uri):
            if not self._id:
                self._id = client.create_multipart_upload(**address)["UploadId"]
            sent = client.upload_part(**address, UploadId=self._id, PartNumber=number, Body=part)
        self._parts.append({"PartNumber": number, "ETag": sent["ETag"]})

    def finish(self) -> None:
        client, address = self._target.client, self._target.address
        if not self._id:
            with errors(self._target.uri):
                client.put_object(**address, Body=bytes(self._waiting))
        else:
            self._send(bytes(self._waiting))
            with errors(self._target.uri):
                client.complete_multipart_upload(
                    **address, UploadId=self._id, MultipartUpload={"Parts": self._parts}
                )
            self._id = ""
        self._waiting.clear()

    def close(self) -> None:
        """Without `finish`: throw away the parts that were sent."""
        if not self.closed and self._id:
            upload, self._id = self._id, ""
            try:
                with errors(self._target.uri):
                    self._target.client.abort_multipart_upload(
                        **self._target.address, UploadId=upload
                    )
            except DriverError:
                pass  # the reason to stop matters more; the store's own rules remove the parts
        super().close()
