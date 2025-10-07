from pathlib import Path

from app.config.settings import load_settings


def test_load_settings_overlays_env(tmp_path: Path, mocker):
    (tmp_path / "base.toml").write_text("app_name='base-app'\n")
    (tmp_path / "dev.toml").write_text("app_name='dev-app'\n")

    mocker.patch.dict("os.environ", {"APP_ENV": "dev"}, clear=False)
    s = load_settings(tmp_path)

    assert s.app_name == "dev-app"
    assert s.env == "dev"
