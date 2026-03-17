"""Low-level HTTP transport for the EvilMail SDK."""

from __future__ import annotations

from typing import Any, Dict, Optional

import httpx

from .exceptions import (
    APIError,
    AuthenticationError,
    ConnectionError,
    ForbiddenError,
    NotFoundError,
    RateLimitError,
    ServerError,
    TimeoutError,
)

_DEFAULT_BASE_URL = "https://evilmail.pro"
_DEFAULT_TIMEOUT = 30.0

_STATUS_MAP = {
    401: AuthenticationError,
    403: ForbiddenError,
    404: NotFoundError,
    429: RateLimitError,
}


def _build_headers(api_key: str) -> Dict[str, str]:
    """Return default headers including the API key."""
    return {
        "X-API-Key": api_key,
        "Accept": "application/json",
    }


def _raise_for_status(response: httpx.Response) -> None:
    """Translate HTTP error responses into typed SDK exceptions."""
    if response.is_success:
        return

    try:
        body = response.json()
    except Exception:
        body = response.text

    if isinstance(body, dict):
        message = body.get("message") or response.reason_phrase or "Unknown error"
    else:
        message = str(body) if body else (response.reason_phrase or "Unknown error")

    exc_cls = _STATUS_MAP.get(response.status_code)
    if exc_cls is not None:
        raise exc_cls(message=message, response_body=body)

    if response.status_code >= 500:
        raise ServerError(
            message=message,
            status_code=response.status_code,
            response_body=body,
        )

    raise APIError(
        message=message,
        status_code=response.status_code,
        response_body=body,
    )


def _unwrap(body: Any) -> Any:
    """Unwrap the ``{status, data}`` envelope returned by the EvilMail API.

    If the response is a dict with a ``"data"`` key, return the inner payload.
    Otherwise return the response as-is for backwards compatibility.
    """
    if isinstance(body, dict) and "data" in body:
        return body["data"]
    return body


# ---------------------------------------------------------------------------
# Synchronous transport
# ---------------------------------------------------------------------------


class SyncHTTPClient:
    """Synchronous HTTP client wrapping ``httpx.Client``."""

    def __init__(
        self,
        api_key: str,
        base_url: str = _DEFAULT_BASE_URL,
        timeout: float = _DEFAULT_TIMEOUT,
    ) -> None:
        self._client = httpx.Client(
            base_url=base_url,
            headers=_build_headers(api_key),
            timeout=timeout,
        )

    # -- public interface ---------------------------------------------------

    def get(
        self,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a GET request and return the decoded response body."""
        return self._request("GET", path, params=params)

    def post(
        self,
        path: str,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a POST request with an optional JSON body."""
        return self._request("POST", path, json=json)

    def put(
        self,
        path: str,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a PUT request with an optional JSON body."""
        return self._request("PUT", path, json=json)

    def delete(
        self,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a DELETE request with optional query params or JSON body."""
        return self._request("DELETE", path, params=params, json=json)

    def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        self._client.close()

    # -- internal -----------------------------------------------------------

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        try:
            response = self._client.request(method, path, params=params, json=json)
        except httpx.ConnectError as exc:
            raise ConnectionError(str(exc)) from exc
        except httpx.TimeoutException as exc:
            raise TimeoutError(str(exc)) from exc

        _raise_for_status(response)

        if response.headers.get("content-type", "").startswith("application/json"):
            body = response.json()
            return _unwrap(body)
        return response.text


# ---------------------------------------------------------------------------
# Asynchronous transport
# ---------------------------------------------------------------------------


class AsyncHTTPClient:
    """Asynchronous HTTP client wrapping ``httpx.AsyncClient``."""

    def __init__(
        self,
        api_key: str,
        base_url: str = _DEFAULT_BASE_URL,
        timeout: float = _DEFAULT_TIMEOUT,
    ) -> None:
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers=_build_headers(api_key),
            timeout=timeout,
        )

    # -- public interface ---------------------------------------------------

    async def get(
        self,
        path: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a GET request and return the decoded response body."""
        return await self._request("GET", path, params=params)

    async def post(
        self,
        path: str,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a POST request with an optional JSON body."""
        return await self._request("POST", path, json=json)

    async def put(
        self,
        path: str,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a PUT request with an optional JSON body."""
        return await self._request("PUT", path, json=json)

    async def delete(
        self,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        """Send a DELETE request with optional query params or JSON body."""
        return await self._request("DELETE", path, params=params, json=json)

    async def close(self) -> None:
        """Close the underlying HTTP connection pool."""
        await self._client.aclose()

    # -- internal -----------------------------------------------------------

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
    ) -> Any:
        try:
            response = await self._client.request(method, path, params=params, json=json)
        except httpx.ConnectError as exc:
            raise ConnectionError(str(exc)) from exc
        except httpx.TimeoutException as exc:
            raise TimeoutError(str(exc)) from exc

        _raise_for_status(response)

        if response.headers.get("content-type", "").startswith("application/json"):
            body = response.json()
            return _unwrap(body)
        return response.text
