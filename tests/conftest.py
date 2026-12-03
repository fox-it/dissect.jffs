from __future__ import annotations

import gzip
from pathlib import Path
from typing import TYPE_CHECKING, BinaryIO

import pytest

if TYPE_CHECKING:
    from collections.abc import Iterator


def absolute_path(filename: str) -> Path:
    return Path(__file__).parent / filename


def gzip_file(filename: str) -> Iterator[BinaryIO]:
    with gzip.GzipFile(absolute_path(filename), "rb") as fh:
        yield fh


@pytest.fixture
def jffs2_bin() -> Iterator[BinaryIO]:
    yield from gzip_file("_data/jffs2.bin.gz")


@pytest.fixture
def jffs2_zlib() -> Iterator[BinaryIO]:
    yield from gzip_file("_data/jffs2.zlib.bin.gz")


@pytest.fixture
def jffs2_router() -> Iterator[BinaryIO]:
    yield from gzip_file("_data/router.bin.gz")


@pytest.fixture
def jffs2_unlink_order() -> Iterator[BinaryIO]:
    # Crafted node by node with valid CRCs. Deletion dirents (ino 0) are stored on flash before the dirents
    # they delete, as garbage collection can leave them: a deleted file, a file deleted and created again
    # with the new dirent first, and a renamed file. One untouched file.
    yield from gzip_file("_data/jffs2_unlink_order.bin.gz")
