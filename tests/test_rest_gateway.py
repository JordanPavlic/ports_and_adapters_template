from urllib import request

from gateways.rest import RestGateway


class DummyHTTPResponse:
    def __init__(self, status: int = 200, data: bytes = b"{}", headers: dict | None = None):
        self.status = status
        self._data = data
        self.headers = headers or {"content-type": "application/json"}

    def read(self) -> bytes:
        return self._data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False


def test_rest_gateway_get_builds_url_and_parses_json(mocker):
    called = {}

    def fake_urlopen(req: request.Request, timeout: float):
        called["url"] = req.full_url
        assert req.get_method() == "GET"
        return DummyHTTPResponse(200, b'{"ok": true}')

    mocker.patch("urllib.request.urlopen", fake_urlopen)

    api = RestGateway("https://api.example.com/")
    resp = api.get("/status", params={"q": "x"})

    assert called["url"].startswith("https://api.example.com/status?")
    assert resp.status_code == 200
    assert resp.parse_json() == {"ok": True}
