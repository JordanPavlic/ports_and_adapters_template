from __future__ import annotations

import json as _json
from collections.abc import Mapping
from typing import Any
from urllib import error, parse, request

from pydantic import BaseModel


class RestResponse(BaseModel):
    status_code: int
    headers: dict[str, str]
    text: str

    def parse_json(self) -> Any:
        if not self.text:
            return None
        return _json.loads(self.text)


class RestGateway:
    """Minimal REST gateway using the standard library (no external deps).

    - Base URL is joined with provided paths.
    - Provides `get`, `post`, `put`, `delete` helpers.
    - Returns `RestResponse` with `.parse_json()` convenience method.
    """

    def __init__(
        self, base_url: str, timeout: float = 10.0, default_headers: Mapping[str, str] | None = None
    ) -> None:
        self.base_url = base_url.rstrip("/") + "/"
        self.timeout = timeout
        self.default_headers: dict[str, str] = {"accept": "application/json"}
        if default_headers:
            self.default_headers.update(default_headers)

    def _request(
        self,
        method: str,
        path: str,
        params: Mapping[str, Any] | None = None,
        json: Any | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> RestResponse:
        url = parse.urljoin(self.base_url, path.lstrip("/"))

        if params:
            qs = parse.urlencode(params, doseq=True)
            sep = "&" if parse.urlparse(url).query else "?"
            url = f"{url}{sep}{qs}"

        body_bytes: bytes | None = None
        req_headers: dict[str, str] = {**self.default_headers}
        if headers:
            req_headers.update(headers)

        if json is not None:
            body_bytes = _json.dumps(json).encode("utf-8")
            req_headers.setdefault("content-type", "application/json")

        req = request.Request(url=url, method=method.upper(), headers=req_headers, data=body_bytes)

        try:
            with request.urlopen(req, timeout=self.timeout) as resp:
                data = resp.read().decode("utf-8", errors="replace")
                return RestResponse(
                    status_code=getattr(resp, "status", 200), headers=dict(resp.headers), text=data
                )
        except error.HTTPError as e:
            data = e.read().decode("utf-8", errors="replace")
            return RestResponse(status_code=e.code, headers=dict(e.headers or {}), text=data)
        except error.URLError as e:
            # Surface network errors as a 0 status to keep type simple
            return RestResponse(status_code=0, headers={}, text=str(e.reason))

    def get(
        self,
        path: str,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> RestResponse:
        return self._request("GET", path, params=params, headers=headers)

    def post(
        self,
        path: str,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> RestResponse:
        return self._request("POST", path, params=params, json=json, headers=headers)

    def put(
        self,
        path: str,
        json: Any | None = None,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> RestResponse:
        return self._request("PUT", path, params=params, json=json, headers=headers)

    def delete(
        self,
        path: str,
        params: Mapping[str, Any] | None = None,
        headers: Mapping[str, str] | None = None,
    ) -> RestResponse:
        return self._request("DELETE", path, params=params, headers=headers)
