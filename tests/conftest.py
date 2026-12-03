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
def jffs2_symlink() -> Iterator[BinaryIO]:
    # mkfs.jffs2 -U -r <dir> -o <file>, from a tree with a/b/f, x/rel -> ../a, x/abs -> /a, toprel -> a
    # and an empty directory
    yield from gzip_file("_data/jffs2_symlink.bin.gz")
