"""T8.2: reading and checking image files before any request (docs/model.md · Images)."""

from __future__ import annotations

import base64
from pathlib import Path

import pytest
from skein.sdk.driver import DriverError

from skein_drivers_model.media import (
    ANTHROPIC_IMAGES,
    MINIMAX_IMAGES,
    OPENAI_IMAGES,
    ImageLimits,
    encoded_size,
    image_type,
    load_images,
)

PNG = b"\x89PNG\r\n\x1a\n" + b"\x00" * 16
JPEG = b"\xff\xd8\xff\xe0" + b"\x00" * 16
GIF = b"GIF89a" + b"\x00" * 16
WEBP = b"RIFF\x10\x00\x00\x00WEBPVP8 " + b"\x00" * 8


@pytest.mark.parametrize(
    ("data", "media_type"),
    [
        (PNG, "image/png"),
        (JPEG, "image/jpeg"),
        (GIF, "image/gif"),
        (b"GIF87a" + b"\x00" * 4, "image/gif"),
        (WEBP, "image/webp"),
        (b"hello, world", None),
        (b"", None),
        (b"RIFF\x10\x00\x00\x00WAVEfmt ", None),
    ],
)
def test_the_type_comes_from_the_bytes(data: bytes, media_type: str | None) -> None:
    assert image_type(data) == media_type


def write(folder: Path, name: str, data: bytes) -> str:
    path = folder / name
    path.write_bytes(data)
    return str(path)


def test_images_are_read_in_order_and_encoded(tmp_path: Path) -> None:
    # the name says nothing: a PNG called .jpg is a PNG
    paths = [write(tmp_path, "b.jpg", PNG), write(tmp_path, "a.gif", JPEG)]
    images = load_images(paths, OPENAI_IMAGES, "openai")
    assert [i.path for i in images] == paths
    assert [i.media_type for i in images] == ["image/png", "image/jpeg"]
    assert base64.b64decode(images[0].data) == PNG
    assert images[0].data_url == "data:image/png;base64," + images[0].data


def test_none_and_an_empty_list_are_no_images() -> None:
    assert load_images(None, OPENAI_IMAGES, "openai") == []
    assert load_images([], OPENAI_IMAGES, "openai") == []


def test_a_missing_file_is_named(tmp_path: Path) -> None:
    missing = str(tmp_path / "nope.png")
    with pytest.raises(DriverError, match="nope.png") as caught:
        load_images([missing], OPENAI_IMAGES, "openai")
    assert caught.value.retryable is False


def test_a_file_that_is_not_an_image_is_refused(tmp_path: Path) -> None:
    path = write(tmp_path, "notes.png", b"just text")
    with pytest.raises(
        DriverError, match=r"anthropic: .*notes.png is not a JPEG, PNG, GIF or WebP"
    ):
        load_images([path], ANTHROPIC_IMAGES, "anthropic")


def test_the_encoded_size() -> None:
    assert [encoded_size(n) for n in (0, 1, 2, 3, 4, 6, 7)] == [0, 4, 4, 4, 8, 8, 12]


def test_the_size_of_one_image_at_its_edge(tmp_path: Path) -> None:
    limits = ImageLimits(per_image=40)
    exact = write(tmp_path, "exact.png", PNG + b"\x00" * (40 - len(PNG)))
    over = write(tmp_path, "over.png", PNG + b"\x00" * (41 - len(PNG)))
    assert len(load_images([exact], limits, "minimax")) == 1
    with pytest.raises(DriverError, match=r"over.png is 41 bytes; minimax takes at most 40"):
        load_images([over], limits, "minimax")


def test_the_encoded_size_of_one_image_at_its_edge(tmp_path: Path) -> None:
    limits = ImageLimits(per_image_encoded=32)  # 24 bytes encode to 32
    exact = write(tmp_path, "exact.png", PNG + b"\x00" * (24 - len(PNG)))
    over = write(tmp_path, "over.png", PNG + b"\x00" * (25 - len(PNG)))
    assert len(load_images([exact], limits, "anthropic")) == 1
    with pytest.raises(DriverError, match=r"over.png is 36 bytes Base64-encoded; anthropic"):
        load_images([over], limits, "anthropic")


def test_the_count_at_its_edge(tmp_path: Path) -> None:
    path = write(tmp_path, "one.png", PNG)
    limits = ImageLimits(count=2)
    assert len(load_images([path, path], limits, "openai")) == 2
    with pytest.raises(DriverError, match="3 images; openai takes at most 2"):
        load_images([path, path, path], limits, "openai")


def test_all_images_together_at_their_edge(tmp_path: Path) -> None:
    path = write(tmp_path, "one.png", PNG)  # 24 bytes, 32 encoded
    limits = ImageLimits(total_encoded=64)
    assert len(load_images([path, path], limits, "openai")) == 2
    with pytest.raises(DriverError, match="96 bytes Base64-encoded together; openai takes"):
        load_images([path, path, path], limits, "openai")


def test_the_limits_of_the_docs() -> None:
    mb = 1_000_000
    assert ImageLimits(count=1500, total_encoded=512 * mb) == OPENAI_IMAGES
    assert (
        ImageLimits(per_image_encoded=10 * mb, count=600, total_encoded=128 * mb)
        == ANTHROPIC_IMAGES
    )
    assert ImageLimits(per_image=10 * mb, count=200, total_encoded=128 * mb) == MINIMAX_IMAGES


def test_a_large_file_is_refused_without_being_read(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = write(tmp_path, "big.png", PNG + b"\x00" * 100)

    def no_read(self: Path) -> bytes:
        raise AssertionError("the file was read")

    monkeypatch.setattr(Path, "read_bytes", no_read)
    with pytest.raises(DriverError, match="big.png"):
        load_images([path], ImageLimits(per_image=50), "minimax")
