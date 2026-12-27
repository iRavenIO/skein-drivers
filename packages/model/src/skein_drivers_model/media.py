"""Reading and checking image and audio files before any request (docs/model.md · Images,
docs/speech.md · Checks before any request). It imports no provider SDK.

A file is read inside the job, by the driver; the engine never reads it. Sizes are checked from
the file system before a file is read, so a file that is too large is never loaded."""

from __future__ import annotations

import base64
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

from skein.sdk.driver import DriverError

MB = 1_000_000  # the stricter reading of the providers' "MB"


@dataclass(frozen=True)
class ImageLimits:
    """A provider's limits on images, in bytes; 0 means no limit of that kind."""

    per_image: int = 0  # one file, as it is
    per_image_encoded: int = 0  # one file, Base64-encoded
    count: int = 0  # images in one call
    total_encoded: int = 0  # all images of a call, Base64-encoded
    types: tuple[str, ...] = ("image/jpeg", "image/png", "image/gif", "image/webp")


# docs/providers.md, read 2026-12-12
OPENAI_IMAGES = ImageLimits(count=1500, total_encoded=512 * MB)
ANTHROPIC_IMAGES = ImageLimits(per_image_encoded=10 * MB, count=600, total_encoded=128 * MB)
GEMINI_IMAGES = ImageLimits(  # read 2026-12-22; no GIF
    count=3600, total_encoded=20 * MB, types=("image/jpeg", "image/png", "image/webp")
)
MINIMAX_IMAGES = ImageLimits(per_image=10 * MB, count=200, total_encoded=128 * MB)


@dataclass(frozen=True)
class Image:
    """An image file, read and Base64-encoded."""

    path: str
    media_type: str
    data: str  # Base64

    @property
    def data_url(self) -> str:
        return f"data:{self.media_type};base64,{self.data}"


def image_type(data: bytes) -> str | None:
    """The media type of an image from its first bytes, or None for anything else."""
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith((b"GIF87a", b"GIF89a")):
        return "image/gif"
    if len(data) >= 12 and data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "image/webp"
    return None


def encoded_size(size: int) -> int:
    """The length of `size` bytes in Base64."""
    return 4 * ((size + 2) // 3)


def _fail(provider: str, message: str) -> DriverError:
    return DriverError(f"{provider}: {message}", kind="invalid_request")


def _size(path: Path) -> int:
    try:
        return path.stat().st_size if path.is_file() else -1
    except OSError:
        return -1


def load_images(paths: Sequence[str] | None, limits: ImageLimits, provider: str) -> list[Image]:
    """Read and check the images of a call, in order. Raises `DriverError(kind="invalid_request")`
    naming the file and the limit it breaks."""
    if not paths:
        return []
    if limits.count and len(paths) > limits.count:
        raise _fail(
            provider, f"{len(paths)} images; {provider} takes at most {limits.count} per call"
        )
    sizes: list[int] = []
    for name in paths:
        path = Path(name)
        size = _size(path)
        if size < 0:
            raise _fail(provider, f"the image {name} is not a file")
        if limits.per_image and size > limits.per_image:
            raise _fail(
                provider,
                f"the image {name} is {size} bytes; {provider} takes at most {limits.per_image}",
            )
        encoded = encoded_size(size)
        if limits.per_image_encoded and encoded > limits.per_image_encoded:
            raise _fail(
                provider,
                f"the image {name} is {encoded} bytes Base64-encoded; {provider} takes at most "
                f"{limits.per_image_encoded}",
            )
        sizes.append(encoded)
    total = sum(sizes)
    if limits.total_encoded and total > limits.total_encoded:
        raise _fail(
            provider,
            f"the images are {total} bytes Base64-encoded together; {provider} takes at most "
            f"{limits.total_encoded}",
        )
    images: list[Image] = []
    for name in paths:
        data = Path(name).read_bytes()
        media_type = image_type(data)
        if media_type is None:
            raise _fail(provider, f"the image {name} is not a JPEG, PNG, GIF or WebP image")
        if media_type not in limits.types:
            taken = ", ".join(limits.types)
            raise _fail(provider, f"the image {name} is {media_type}; {provider} takes {taken}")
        images.append(Image(name, media_type, base64.b64encode(data).decode("ascii")))
    return images


@dataclass(frozen=True)
class AudioLimits:
    """A provider's audio formats (file extensions, lower case) and its size limit in bytes."""

    formats: frozenset[str]
    limit: int


# docs/providers.md, read 2026-12-12
OPENAI_AUDIO = AudioLimits(
    frozenset({"flac", "mp3", "mp4", "mpeg", "mpga", "m4a", "ogg", "wav", "webm"}), 25 * MB
)
MINIMAX_AUDIO = AudioLimits(
    frozenset({"wav", "aiff", "flac", "m4a", "mp3", "aac", "opus", "ogg"}), 50 * MB
)


@dataclass(frozen=True)
class Audio:
    """An audio file, read."""

    path: str
    name: str  # the file name, sent with the file
    data: bytes


def load_audio(path: str, limits: AudioLimits, provider: str) -> Audio:
    """Read and check an audio file. Raises a `DriverError` of kind `invalid_request` that
    names the file and the limit it breaks. The size is checked before the file is read."""
    file = Path(path)
    size = _size(file)
    if size < 0:
        raise _fail(provider, f"the audio {path} is not a file")
    extension = file.suffix.lower().removeprefix(".")
    if extension not in limits.formats:
        raise _fail(
            provider,
            f"the audio {file.name}: {provider} takes {', '.join(sorted(limits.formats))} files",
        )
    if size > limits.limit:
        raise _fail(
            provider, f"the audio {path} is {size} bytes; {provider} takes at most {limits.limit}"
        )
    return Audio(path, file.name, file.read_bytes())
