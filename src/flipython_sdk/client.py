from __future__ import annotations

from typing import Optional

import httpx


class Client:
    def __init__(
        self,
        base_url: str,
        api_key: Optional[str] = None,
    ):
        self.base_url = base_url
        self.api_key = api_key

        headers = {}
        if api_key is not None:
            headers["Authorization"] = f"Bearer {api_key}"

        self._client = httpx.Client(
            base_url=base_url,
            timeout=2.0,
            headers=headers,
        )

    def is_enabled(
        self,
        flag_key: str,
    ) -> bool:
        response = self._client.post(
            "/feature-flags/by-key",
            json={
                "key": flag_key,
            },
        )

        response.raise_for_status()

        data = response.json()

        return data["enabled"]
