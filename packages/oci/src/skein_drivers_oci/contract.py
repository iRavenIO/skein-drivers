"""The contract: tags, manifests and referrers of an image, a new tag and a removal, and raw
calls below `/v2/`. It says which names and paths are taken. No I/O here (docs/oci.md)."""

import re
from typing import Any, ClassVar
from urllib.parse import unquote

from skein import Driver, capability
from skein.sdk.driver import DriverError

NAMES = ("tags", "manifest", "digest", "image_config", "referrers", "tag", "delete")
PART = r"[a-z0-9]+(?:(?:\.|_|__|-+)[a-z0-9]+)*"
REPOSITORY = re.compile(rf"{PART}(?:/{PART})*")
TAG = re.compile(r"[a-zA-Z0-9_][a-zA-Z0-9._-]{0,127}")
DIGEST = re.compile(r"sha256:[a-f0-9]{64}|sha512:[a-f0-9]{128}")


class Oci(Driver):
    """Read, tag and remove the images of a container registry.

    A `repository` is the name without the host, such as `library/alpine`. A `reference` is a tag
    or a digest."""

    # The names the runtime of the generated drivers makes methods for.
    operations: ClassVar[dict[str, dict[str, Any]]] = {
        name: {"method": "GET", "path": "/"} for name in NAMES
    }

    @capability(read_only=True)
    def tags(self, repository: str) -> Any:
        """The tags of an image: `name`, `tags` and `truncated`."""
        raise NotImplementedError

    @capability(read_only=True)
    def manifest(self, repository: str, reference: str) -> Any:
        """The parts of an image, or its platforms: `digest`, `media_type` and `manifest`."""
        raise NotImplementedError

    @capability(read_only=True)
    def digest(self, repository: str, reference: str) -> Any:
        """The `digest` of an image."""
        raise NotImplementedError

    @capability(read_only=True)
    def image_config(self, repository: str, reference: str, platform: str = "linux/amd64") -> Any:
        """`labels`, `user`, `created`, `os`, `architecture` and the whole `config` of an image.
        For an image of more platforms, `platform` says which one."""
        raise NotImplementedError

    @capability(read_only=True)
    def referrers(self, repository: str, digest: str) -> Any:
        """What refers to an image, such as signatures and lists of parts: `manifests` and
        `truncated`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def tag(self, repository: str, reference: str, tag: str) -> Any:
        """Give an image one more tag. The manifest is written back byte for byte."""
        raise NotImplementedError

    @capability(idempotent=True)
    def delete(self, repository: str, digest: str) -> Any:
        """Remove an image by its digest. A tag is refused."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_download(
        self, path: str, to: str, query: dict[str, Any] | None = None, sha256: str | None = None
    ) -> Any:
        """Save what `api_get` would read into the file `to`, and give its `path`, `size` and
        `sha256`. A relative `to` stays in the project's folder."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """Read below `/v2/`, such as `/v2/_catalog`."""
        raise NotImplementedError

    @capability(read_only=True)
    def api_head(self, path: str, params: dict[str, Any] | None = None) -> Any:
        """The status and the headers of what `api_get` reads."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_put(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """A `PUT` below `/v2/`."""
        raise NotImplementedError

    @capability(idempotent=True)
    def api_delete(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """A `DELETE` below `/v2/`. The removal of a tag is refused."""
        raise NotImplementedError

    @capability()
    def api_post(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """A `POST` below `/v2/`."""
        raise NotImplementedError

    @capability()
    def api_patch(self, path: str, params: dict[str, Any] | None = None, body: Any = None) -> Any:
        """A `PATCH` below `/v2/`."""
        raise NotImplementedError

    def precheck(self, capability: str, params: dict[str, Any]) -> None:
        if capability.startswith("api_"):
            self._check_path(capability, params["path"])
            return
        for name, form, what in (
            ("repository", REPOSITORY, "a repository, such as library/alpine"),
            ("reference", None, "a tag or a digest"),
            ("digest", DIGEST, "a digest, such as sha256:..."),
            ("tag", TAG, "a tag"),
        ):
            if name not in params:
                continue
            value = params[name]
            good = (
                TAG.fullmatch(value) or DIGEST.fullmatch(value)
                if form is None
                else form.fullmatch(value)
            )
            if not good:
                raise refused(f"{value!r} is not {what}")

    def _check_path(self, capability: str, path: str) -> None:
        parts = unquote(path).split("/")
        inner = parts[1:-1] if parts[-1] == "" else parts[1:]
        if parts[0] or inner[:1] != ["v2"] or any(part in ("", ".", "..") for part in inner):
            raise refused(f"{self._real_path(path)!r} is not a path below /v2/")
        if capability != "api_delete":
            return
        tag = len(inner) > 2 and inner[-2] == "manifests" and not DIGEST.fullmatch(inner[-1])
        if tag or inner[-2:-1] == ["tags"] or inner[-3:-1] == ["tags", "reference"]:
            text = f"DELETE {self._real_path(path)} removes a tag, and with some registries the"
            raise refused(f"{text} image with it: remove the image by its digest")

    def _real_path(self, path: str) -> str:
        """The path as it would be sent. A driver with an address adds what stands before."""
        return path


def refused(text: str) -> DriverError:
    return DriverError(text, kind="invalid_request", data={"sent": False})
