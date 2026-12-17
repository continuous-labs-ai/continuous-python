import os
from typing import Union

import httpx

from .types import BeforeRequestContext, BeforeRequestHook


class APIKeyFallbackHook(BeforeRequestHook):
    """Sends the key in CONTINUOUS_API_KEY_AUTH, the variable earlier SDK versions read,
    when the client has no API key and CONTINUOUS_API_KEY is not set."""

    def before_request(
        self, hook_ctx: BeforeRequestContext, request: httpx.Request
    ) -> Union[httpx.Request, Exception]:
        if "authorization" in request.headers or os.getenv("CONTINUOUS_API_KEY"):
            return request
        key = os.getenv("CONTINUOUS_API_KEY_AUTH")
        if key:
            request.headers["Authorization"] = (
                key if key[:7].lower() == "bearer " else f"Bearer {key}"
            )
        return request
