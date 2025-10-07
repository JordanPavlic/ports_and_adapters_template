import os
import sys

from entrypoint.cli import main


def test_entrypoint_cli_main_prints_name(mocker, capsys):
    mocker.patch.dict(os.environ, {"APP_ENV": "dev"}, clear=False)
    mocker.patch.object(sys, "argv", ["app", "--name", "QA"])  # parsed by adapters.inbound.cli
    main()
    out = capsys.readouterr().out.strip()
    assert out.endswith("QA!")
