import httpx

from continuous.sdkconfiguration import SDKConfiguration

from .types import SDKInitHook

# Create, start, stop and save answer once the Box or Snapshot is ready, which the API
# allows up to about 60 seconds for. httpx's own default of 5 seconds ends those calls
# on the client while the server still completes them.
DEFAULT_TIMEOUT = httpx.Timeout(90.0, connect=10.0)


class DefaultTimeoutHook(SDKInitHook):
    """Gives the HTTP clients the SDK makes itself a timeout that outlasts the API's
    longest wait. A client the caller passes keeps its own timeout, and timeout_ms
    still overrides either."""

    def sdk_init(self, config: SDKConfiguration) -> SDKConfiguration:
        if not config.client_supplied and isinstance(config.client, httpx.Client):
            config.client.timeout = DEFAULT_TIMEOUT
        if not config.async_client_supplied and isinstance(
            config.async_client, httpx.AsyncClient
        ):
            config.async_client.timeout = DEFAULT_TIMEOUT
        return config
