# Connect

## Overview

Let an agent get its own API key: it starts a request, a person allows it in the Continuous app, and the agent gets the key. These operations need no API key.

### Available Operations

* [start](#start) - Start connecting an agent
* [create_token](#create_token) - Get the agent's API key

## start

Starts a request for an API key, which a person then allows in the Continuous app. Show the person `verification_uri_complete` and `user_code`, and poll `POST /v1/connect/token` with `device_code`. The request lasts 10 minutes. Needs no API key.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-connect" method="post" path="/v1/connect" -->
```python
from continuous import Continuous


with Continuous() as c_client:

    res = c_client.connect.start(name="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                  | Type                                                                                                       | Required                                                                                                   | Description                                                                                                |
| ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `name`                                                                                                     | *str*                                                                                                      | :heavy_check_mark:                                                                                         | What the person should know the agent by, for example Claude Code on my-laptop. It also names the API key. |
| `retries`                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                           | :heavy_minus_sign:                                                                                         | Configuration to override the default retry behavior of the client.                                        |

### Response

**[models.StartedConnect](../../models/startedconnect.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 408, 413, 415, 429       | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create_token

Returns the API key of a request that a person allowed, once. Until then it returns 400 with a code from RFC 8628: `authorization_pending` while the person has not answered, so ask again after `interval` seconds; `slow_down` when you ask too often, so wait 5 seconds longer; `access_denied` when the person did not allow it; and `expired_token` when the request is over. A code that is unknown or was already used returns `invalid_grant`. After a 503, ask again with the same code. Needs no API key.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-connect-token" method="post" path="/v1/connect/token" -->
```python
from continuous import Continuous


with Continuous() as c_client:

    res = c_client.connect.create_token(device_code="<value>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `device_code`                                                       | *str*                                                               | :heavy_check_mark:                                                  | The device_code of the request.                                     |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ConnectedAgent](../../models/connectedagent.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 408, 413, 415            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |