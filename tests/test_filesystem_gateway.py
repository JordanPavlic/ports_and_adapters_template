from pathlib import Path

from gateways.filesystem import LocalFileSystemGateway


def test_local_filesystem_gateway_roundtrip(tmp_path: Path):
    fs = LocalFileSystemGateway()
    p = tmp_path / "a" / "b.txt"

    fs.write_text(p, "hello")
    assert fs.exists(p)
    assert fs.read_text(p) == "hello"

    fs.write_bytes(tmp_path / "c.bin", b"xyz")
    assert fs.read_bytes(tmp_path / "c.bin") == b"xyz"

    items = fs.list_dir(tmp_path)
    names = sorted(i.name for i in items)
    assert names == ["a", "c.bin"]

    # copy and move
    fs.copy(p, tmp_path / "copy.txt")
    assert fs.read_text(tmp_path / "copy.txt") == "hello"
    fs.move(tmp_path / "copy.txt", tmp_path / "moved.txt")
    assert fs.exists(tmp_path / "moved.txt")
    fs.remove_file(tmp_path / "moved.txt")
    assert not fs.exists(tmp_path / "moved.txt")
