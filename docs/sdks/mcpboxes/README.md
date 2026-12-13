# Mcpboxes

## Overview

Start MCP Boxes from MCP Box Snapshots. Each MCP Box serves its Snapshot's tools over MCP in front of an API Box. Stop, start and delete them.

### Available Operations

* [list](#list) - List MCP Boxes
* [create](#create) - Create MCP Box
* [delete](#delete) - Delete MCP Box
* [get](#get) - Get MCP Box
* [update](#update) - Update MCP Box
* [save_snapshot](#save_snapshot) - Save MCP Box as Snapshot
* [start](#start) - Start MCP Box
* [stop](#stop) - Stop MCP Box

## list

Returns the workspace's MCP Boxes, newest first. Results can be filtered by status and Snapshot. With deleted=true, it returns the MCP Boxes deleted in the last 14 days instead.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-mcpboxes" method="get" path="/v1/mcpbox" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                                                                                                 | Type                                                                                                                                                                                      | Required                                                                                                                                                                                  | Description                                                                                                                                                                               |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                                                                                                  | [Optional[models.ListMcpboxesStatus]](../../models/listmcpboxesstatus.md)                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                        | Only MCP Boxes with this status.                                                                                                                                                          |
| `snapshot_id`                                                                                                                                                                             | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Only MCP Boxes that serve this Snapshot.                                                                                                                                                  |
| `metadata`                                                                                                                                                                                | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Only MCP Boxes whose metadata contains this JSON object, for example {"team":"payments"}. A key matches when its value is equal; a nested object matches when it contains the given keys. |
| `limit`                                                                                                                                                                                   | *Optional[int]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Page size. Values below 1 use 50. Values above 200 use 200.                                                                                                                               |
| `cursor`                                                                                                                                                                                  | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Opaque next_cursor value from a previous page.                                                                                                                                            |
| `deleted`                                                                                                                                                                                 | *Optional[bool]*                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                        | List only the MCP Boxes deleted in the last 14 days, each with when it was deleted, in place of those not deleted.                                                                        |
| `retries`                                                                                                                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                        | Configuration to override the default retry behavior of the client.                                                                                                                       |

### Response

**[models.ListMcpboxesResponseResponse](../../models/listmcpboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 422                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates an MCP Box that serves an MCP Box Snapshot's tools over MCP in front of an API Box, and starts it. The API Box must be in the workspace and started from the API Box Snapshot the MCP Box Snapshot was built against. It returns at once with status starting and the MCP Box's token; get the MCP Box until it is running. Send MCP requests to its endpoint followed by /mcp, with the token in X-Continuous-Token. The MCP Box keeps no state: its tools read and change the API Box, and a tool call while the API Box is stopped returns the API Box's refusal as a tool error.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-mcpbox" method="post" path="/v1/mcpbox" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.create(apibox_id="abx_01J8Z5X4K70000000000000001", snapshot_id="mbs_01J8Z5X4K70000000000000007", name="billing-tools")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                       | Type                                                                                                                                                                                            | Required                                                                                                                                                                                        | Description                                                                                                                                                                                     |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `apibox_id`                                                                                                                                                                                     | *str*                                                                                                                                                                                           | :heavy_check_mark:                                                                                                                                                                              | An API Box of the workspace, started from the API Box Snapshot the MCP Box Snapshot was built against.                                                                                          |
| `snapshot_id`                                                                                                                                                                                   | *str*                                                                                                                                                                                           | :heavy_check_mark:                                                                                                                                                                              | A ready MCP Box Snapshot of the workspace or the catalog.                                                                                                                                       |
| `idempotency_key`                                                                                                                                                                               | *Optional[str]*                                                                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                              | Optional key for retrying this create safely. A retry with the same key and request returns the same MCP Box and token. The same key with a different request returns 409 idempotency_conflict. |
| `metadata`                                                                                                                                                                                      | *Optional[Any]*                                                                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                              | Customer JSON metadata, up to 16 KiB and 64 nesting levels.                                                                                                                                     |
| `name`                                                                                                                                                                                          | *Optional[str]*                                                                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                              | Name for the MCP Box. Omission generates a name.                                                                                                                                                |
| `retries`                                                                                                                                                                                       | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                              | Configuration to override the default retry behavior of the client.                                                                                                                             |

### Response

**[models.CreateMCPBoxResponse](../../models/createmcpboxresponse.md)**

### Errors

| Error Type                                  | Status Code                                 | Content Type                                |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| errors.APIError                             | 400, 401, 404, 408, 409, 413, 415, 422, 429 | application/problem+json                    |
| errors.APIError                             | 500, 503                                    | application/problem+json                    |
| errors.ContinuousDefaultError               | 4XX, 5XX                                    | \*/\*                                       |

## delete

Deletes an MCP Box, running or stopped. Its API Box stays. Its runtime is released after the response.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-mcpbox" method="delete" path="/v1/mcpbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    c_client.mcpboxes.delete(id="<id>")

    # Use the SDK ...

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | MCP Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## get

Returns an MCP Box, its status and its connection: its endpoint and token, whether it is running or stopped. Requests reach it only while it is running.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-mcpbox" method="get" path="/v1/mcpbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | MCP Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetMCPBoxResponse](../../models/getmcpboxresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames an MCP Box or replaces its metadata. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-mcpbox" method="patch" path="/v1/mcpbox/{id}" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                    | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `id`                                                                                         | *str*                                                                                        | :heavy_check_mark:                                                                           | MCP Box ID.                                                                                  |
| `metadata`                                                                                   | *Optional[Any]*                                                                              | :heavy_minus_sign:                                                                           | Replacement customer JSON metadata, up to 16 KiB and 64 nesting levels, or null to clear it. |
| `name`                                                                                       | *Optional[str]*                                                                              | :heavy_minus_sign:                                                                           | New name.                                                                                    |
| `retries`                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                             | :heavy_minus_sign:                                                                           | Configuration to override the default retry behavior of the client.                          |

### Response

**[models.MCPBox](../../models/mcpbox.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 413, 415, 422 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## save_snapshot

Saves an MCP Box and the API Box it fronts as a new MCP Box Snapshot and a new API Box Snapshot, both ready or neither. The API Box must be running; a paused one is woken, and it keeps running and serving while its state freezes. The response returns the MCP Box Snapshot ready when the save finishes within about 20 seconds, else building; get the MCP Box Snapshot until it is ready or failed. A failed save has the error code save_failed, or state_too_large for a state over the 1 GiB state limit. The MCP Box Snapshot serves the MCP Box's tools and is built against the API Box Snapshot, which holds the API Box's service and its state when the save starts. Create an API Box from apibox_snapshot_id, then an MCP Box from the MCP Box Snapshot in front of it. Both Snapshots outlive the Boxes. An MCP Box whose API Box was deleted returns 409 mcpbox_apibox_gone; a starting API Box returns 409 apibox_starting; a stopping or stopped one returns 409 apibox_stopped; one whose runtime cannot save its state returns 409 mcpbox_rebuild_required; an API Box whose state another save is freezing returns 409 mcpbox_save_in_progress.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-mcpbox-snapshot" method="post" path="/v1/mcpbox/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.save_snapshot(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                              | Type                                                                                                                                                                                                   | Required                                                                                                                                                                                               | Description                                                                                                                                                                                            |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `id`                                                                                                                                                                                                   | *str*                                                                                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                     | ID of the Box to save.                                                                                                                                                                                 |
| `idempotency_key`                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                     | Optional key for retrying this save safely. A retry with the same key and request returns the Snapshot the first save created. The same key with a different request returns 409 idempotency_conflict. |
| `metadata`                                                                                                                                                                                             | *Optional[Any]*                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                     | Customer JSON metadata, up to 16 KiB and 64 nesting levels.                                                                                                                                            |
| `name`                                                                                                                                                                                                 | *Optional[str]*                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                     | Name for the Snapshot. Omission generates a name.                                                                                                                                                      |
| `retries`                                                                                                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                     | Configuration to override the default retry behavior of the client.                                                                                                                                    |

### Response

**[models.MCPBoxSnapshot](../../models/mcpboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## start

Starts a stopped MCP Box in front of its API Box, and returns at once with status starting; get the MCP Box until it is running. A stopped API Box starts too; one that is still stopping returns 409 apibox_not_stopped. Its token stays the same; its get returns it. A running, starting or stopping MCP Box returns 409 mcpbox_not_stopped, and one whose API Box was deleted 409 mcpbox_apibox_gone.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-mcpbox" method="post" path="/v1/mcpbox/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.start(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | MCP Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.MCPBox](../../models/mcpbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409, 429            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## stop

Stops a running MCP Box and releases its runtime, and its token stays for the next start. Its API Box stops too, unless another Web Box or MCP Box in front of it is starting or running. It returns at once with status stopping; get the MCP Box until it is stopped. A stopped MCP Box is returned unchanged; a starting one returns 409 mcpbox_starting.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-mcpbox" method="post" path="/v1/mcpbox/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.mcpboxes.stop(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | MCP Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.MCPBox](../../models/mcpbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |