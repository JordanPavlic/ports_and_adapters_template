import os
import tomllib
from pathlib import Path
from typing import Any

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "ports-and-adapters-template"
    env: str = "dev"


def _read_toml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open("rb") as f:
        return tomllib.load(f)


def load_settings(config_dir: Path | None = None) -> Settings:
    base = (config_dir or Path("config")).resolve()
    env = os.getenv("APP_ENV", "dev")

    data: dict[str, Any] = {}
    data.update(_read_toml(base / "base.toml"))
    data.update(_read_toml(base / f"{env}.toml"))
    return Settings(app_name=data.get("app_name", "ports-and-adapters-template"), env=env)

