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
def jffs2_replay() -> Iterator[BinaryIO]:
    # Crafted node by node with valid CRCs, modelling the node logs the kernel writes: a file overwritten in
    # the middle (also with the newest node first on flash), data nodes stored out of version order, truncate
    # followed by a write past the end (with a JFFS2_COMPR_ZERO hole node), a hole node between data, a zlib
    # page rewritten and partly overwritten, a chmod-only node and a plain truncation.
    yield from gzip_file("_data/jffs2_replay.bin.gz")
