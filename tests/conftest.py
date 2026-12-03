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
def jffs2_lzo() -> Iterator[BinaryIO]:
    # mkfs.jffs2 -U -X lzo -y 90:lzo -r <dir> -o <file>, from a tree with small.txt, dir/text.txt
    # (600 numbered lines), dir/link -> ../small.txt and an empty directory
    yield from gzip_file("_data/jffs2_lzo.bin.gz")
