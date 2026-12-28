# McpBoxes

## Overview

Start MCP Boxes from MCP Box Snapshots. Each MCP Box serves its Snapshot's tools over MCP in front of an API Box. Stop, start and delete them.

### Available Operations

* [list](#list) - List MCP Boxes
* [create](#create) - Create MCP Box
* [delete](#delete) - Delete MCP Box
* [get](#get) - Get MCP Box
* [update](#update) - Update MCP Box
* [save](#save) - Save MCP Box as Snapshot
* [start](#start) - Start MCP Box
* [stop](#stop) - Stop MCP Box

## list

Returns the workspace's MCP Boxes, newest first, without their connections. Results can be filtered by status, Snapshot and metadata. With deleted=true, it returns the MCP Boxes deleted in the last 14 days instead, each with the status deleted.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-mcp-boxes" method="get" path="/v1/mcp-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                    | [Optional[models.ListMcpBoxesStatus]](../../models/listmcpboxesstatus.md)                                   | :heavy_minus_sign:                                                                                          | Only MCP Boxes with this status.                                                                            |
| `snapshot_id`                                                                                               | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Only MCP Boxes that serve this Snapshot.                                                                    |
| `metadata`                                                                                                  | Dict[str, *str*]                                                                                            | :heavy_minus_sign:                                                                                          | Only MCP Boxes whose metadata has each given key with the given value, for example metadata[team]=payments. |
| `limit`                                                                                                     | *Optional[int]*                                                                                             | :heavy_minus_sign:                                                                                          | Page size. Values below 1 use 50. Values above 200 use 200.                                                 |
| `cursor`                                                                                                    | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Opaque next_cursor value from a previous page.                                                              |
| `deleted`                                                                                                   | *Optional[bool]*                                                                                            | :heavy_minus_sign:                                                                                          | List only the MCP Boxes deleted in the last 14 days, in place of those not deleted.                         |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.ListMcpBoxesResponseResponse](../../models/listmcpboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates an MCP Box that serves an MCP Box Snapshot's tools over MCP in front of an API Box, and returns it running, with its connection. The API Box must be in the workspace and started from the API Box Snapshot the MCP Box Snapshot was built against. Send MCP requests to the connection's endpoint followed by /mcp, with its token in X-Continuous-Token. The MCP Box keeps no state: its tools read and change the API Box, and a tool call while the API Box is stopped returns the API Box's refusal as a tool error. An MCP Box that fails to start returns 500 box_start_failed and is deleted. One that is still starting after about 60 seconds returns 409 box_starting and keeps starting; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-mcp-box" method="post" path="/v1/mcp-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.create(api_box_id="<id>", snapshot_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                             | Type                                                                                                                                                                                  | Required                                                                                                                                                                              | Description                                                                                                                                                                           |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `api_box_id`                                                                                                                                                                          | *str*                                                                                                                                                                                 | :heavy_check_mark:                                                                                                                                                                    | An API Box of the workspace, started from the API Box Snapshot the MCP Box Snapshot was built against.                                                                                |
| `snapshot_id`                                                                                                                                                                         | *str*                                                                                                                                                                                 | :heavy_check_mark:                                                                                                                                                                    | A ready MCP Box Snapshot of the workspace or the catalog.                                                                                                                             |
| `idempotency_key`                                                                                                                                                                     | *Optional[str]*                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                    | Optional key for retrying this create safely. A retry with the same key and request returns the same MCP Box. The same key with a different request returns 409 idempotency_conflict. |
| `metadata`                                                                                                                                                                            | Dict[str, *str*]                                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                    | Customer metadata. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all.                                                   |
| `name`                                                                                                                                                                                | *Optional[str]*                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                    | Name for the MCP Box. Omission generates a name.                                                                                                                                      |
| `retries`                                                                                                                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                      | :heavy_minus_sign:                                                                                                                                                                    | Configuration to override the default retry behavior of the client.                                                                                                                   |

### Response

**[models.MCPBox](../../models/mcpbox.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 429 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## delete

Deletes an MCP Box, running or stopped. Its API Box stays. Its runtime is released after the response.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-mcp-box" method="delete" path="/v1/mcp-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.mcp_boxes.delete(id="<id>")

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

Returns an MCP Box with its connection, whether it is running or stopped. Requests reach it only while it is running.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-mcp-box" method="get" path="/v1/mcp-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.get(id="<id>")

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
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames an MCP Box or replaces its metadata, and returns it with its connection. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-mcp-box" method="patch" path="/v1/mcp-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                            | Type                                                                                                                                                                 | Required                                                                                                                                                             | Description                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                 | *str*                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                   | MCP Box ID.                                                                                                                                                          |
| `metadata`                                                                                                                                                           | Dict[str, *str*]                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Replacement customer metadata, or null to clear it. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all. |
| `name`                                                                                                                                                               | *Optional[str]*                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                   | New name.                                                                                                                                                            |
| `retries`                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                  |

### Response

**[models.MCPBox](../../models/mcpbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 408, 413, 415  | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## save

Saves a running MCP Box, and its state when the save starts, as an MCP Box Snapshot, and returns the Snapshot once it is ready. The MCP Box keeps running and serving while its state freezes, and a paused one is woken. It saves the API Box it is in front of too, both ready or neither: the Snapshot's api_box_snapshot_id names the API Box Snapshot of the API Box's state, and that API Box must be running. A save that fails returns 500 save_failed, and one whose state is over the 1 GiB state limit 413 state_too_large; to save again, send a new Idempotency-Key, because the same key keeps returning that failure. A starting MCP Box returns 409 box_starting, and a stopping or stopped one 409 box_stopped. While another save freezes its state, it returns 409 save_in_progress. A save still running after about 60 seconds returns 409 save_in_progress and keeps running; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-mcp-box" method="post" path="/v1/mcp-boxes/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.save(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                         | Type                                                                                                                                                                                                              | Required                                                                                                                                                                                                          | Description                                                                                                                                                                                                       |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                              | *str*                                                                                                                                                                                                             | :heavy_check_mark:                                                                                                                                                                                                | ID of the Box to save.                                                                                                                                                                                            |
| `idempotency_key`                                                                                                                                                                                                 | *Optional[str]*                                                                                                                                                                                                   | :heavy_minus_sign:                                                                                                                                                                                                | Optional key for retrying this save safely. A retry with the same key and request waits for and returns the Snapshot the first save made. The same key with a different request returns 409 idempotency_conflict. |
| `metadata`                                                                                                                                                                                                        | Dict[str, *str*]                                                                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                | String keys and values for the Snapshot: up to 50 keys of up to 40 characters, each with a value of up to 500 characters, and 16 KiB in all.                                                                      |
| `name`                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                   | :heavy_minus_sign:                                                                                                                                                                                                | Name for the Snapshot. Omission generates a name.                                                                                                                                                                 |
| `retries`                                                                                                                                                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                | Configuration to override the default retry behavior of the client.                                                                                                                                               |

### Response

**[models.MCPBoxSnapshot](../../models/mcpboxsnapshot.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 409, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## start

Starts a stopped MCP Box in front of its API Box, and returns it running, with its connection. Its token stays the same. A stopped API Box starts too, and the response waits until both run. A running or starting MCP Box is returned once it runs and its API Box is not starting; one whose API Box is stopped after it failed to start returns 500 box_start_failed. A stopping MCP Box, or one whose API Box is stopping, returns 409 box_stopping, and one whose API Box was deleted 409 api_box_gone. An MCP Box, or an API Box it started, that fails to start returns 500 box_start_failed and is stopped again. One that is still starting after about 60 seconds, or whose API Box is, returns 409 box_starting; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-mcp-box" method="post" path="/v1/mcp-boxes/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.start(id="<id>")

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

Stops a running MCP Box and returns it stopped, with its connection: its runtime is released, and its token stays for the next start. A stopped or stopping MCP Box is returned once it is stopped. Its API Box stops too, which saves its state, unless another Web Box or MCP Box in front of it is starting or running; the response then waits until the API Box is stopped. A starting MCP Box returns 409 box_starting. One that is still stopping after about 60 seconds, or whose API Box is, returns 409 box_stopping; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-mcp-box" method="post" path="/v1/mcp-boxes/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_boxes.stop(id="<id>")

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