from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Protocol, Union, runtime_checkable

Pathish = Union[str, os.PathLike[str], Path]


@runtime_checkable
class FileSystemGateway(Protocol):
    """Filesystem gateway protocol independent of application ports.

    Ports/adapters can rely on this to perform I/O without binding to a specific
    filesystem (local, in-memory, remote mounts, etc.).
    """

    def read_text(self, path: Pathish, encoding: str = "utf-8") -> str: ...
    def write_text(self, path: Pathish, data: str, encoding: str = "utf-8") -> None: ...
    def read_bytes(self, path: Pathish) -> bytes: ...
    def write_bytes(self, path: Pathish, data: bytes) -> None: ...
    def exists(self, path: Pathish) -> bool: ...
    def list_dir(self, path: Pathish) -> list[Path]: ...
    def makedirs(self, path: Pathish, exist_ok: bool = True, parents: bool = True) -> None: ...
    def remove_file(self, path: Pathish, missing_ok: bool = True) -> None: ...
    def remove_dir(self, path: Pathish) -> None: ...
    def move(self, src: Pathish, dst: Pathish) -> None: ...
    def copy(self, src: Pathish, dst: Pathish) -> None: ...


class LocalFileSystemGateway:
    """Concrete local filesystem implementation of FileSystemGateway."""

    def _p(self, p: Pathish) -> Path:
        return p if isinstance(p, Path) else Path(p)

    def read_text(self, path: Pathish, encoding: str = "utf-8") -> str:
        return self._p(path).read_text(encoding=encoding)

    def write_text(self, path: Pathish, data: str, encoding: str = "utf-8") -> None:
        p = self._p(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data, encoding=encoding)

    def read_bytes(self, path: Pathish) -> bytes:
        return self._p(path).read_bytes()

    def write_bytes(self, path: Pathish, data: bytes) -> None:
        p = self._p(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    def exists(self, path: Pathish) -> bool:
        return self._p(path).exists()

    def list_dir(self, path: Pathish) -> list[Path]:
        p = self._p(path)
        if not p.exists():
            return []
        return [c for c in p.iterdir()]

    def makedirs(self, path: Pathish, exist_ok: bool = True, parents: bool = True) -> None:
        self._p(path).mkdir(exist_ok=exist_ok, parents=parents)

    def remove_file(self, path: Pathish, missing_ok: bool = True) -> None:
        p = self._p(path)
        try:
            p.unlink()
        except FileNotFoundError:
            if not missing_ok:
                raise

    def remove_dir(self, path: Pathish) -> None:
        shutil.rmtree(self._p(path))

    def move(self, src: Pathish, dst: Pathish) -> None:
        shutil.move(str(self._p(src)), str(self._p(dst)))

    def copy(self, src: Pathish, dst: Pathish) -> None:
        s, d = self._p(src), self._p(dst)
        if s.is_dir():
            if d.exists():
                shutil.rmtree(d)
            shutil.copytree(s, d)
        else:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
