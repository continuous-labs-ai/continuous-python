# McpBoxSnapshots

## Overview

MCP Box Snapshots are what MCP Boxes start from: the catalog's, a build's, or a saved MCP Box.

### Available Operations

* [list](#list) - List MCP Box Snapshots
* [delete](#delete) - Delete MCP Box Snapshot
* [get](#get) - Get MCP Box Snapshot
* [update](#update) - Update MCP Box Snapshot
* [clone](#clone) - Clone MCP Box Snapshot

## list

Returns the workspace's MCP Box Snapshots and the catalog's, newest first. Results can be filtered by source, by the Box a Snapshot was saved from, and by metadata.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-mcp-box-snapshots" method="get" path="/v1/mcp-box-snapshots" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_box_snapshots.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `source`                                                                                                    | [Optional[models.ListMcpBoxSnapshotsSource]](../../models/listmcpboxsnapshotssource.md)                     | :heavy_minus_sign:                                                                                          | Only Snapshots with this source.                                                                            |
| `source_box_id`                                                                                             | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Only the Snapshots saved from this Box.                                                                     |
| `metadata`                                                                                                  | Dict[str, *str*]                                                                                            | :heavy_minus_sign:                                                                                          | Only Snapshots whose metadata has each given key with the given value, for example metadata[team]=payments. |
| `limit`                                                                                                     | *Optional[int]*                                                                                             | :heavy_minus_sign:                                                                                          | Page size. Values below 1 use 50. Values above 200 use 200.                                                 |
| `cursor`                                                                                                    | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Opaque next_cursor value from a previous page.                                                              |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.ListMcpBoxSnapshotsResponseResponse](../../models/listmcpboxsnapshotsresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## delete

Deletes an MCP Box Snapshot. The API Box Snapshot it was built against stays. One that MCP Boxes serve returns 409 snapshot_in_use; delete those MCP Boxes first. While a build that starts from it runs, it returns 409 snapshot_build_running; retry after the build ends. Catalog Snapshots cannot be deleted.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-mcp-box-snapshot" method="delete" path="/v1/mcp-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.mcp_box_snapshots.delete(id="<id>")

    # Use the SDK ...

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Snapshot ID.                                                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 403, 404, 409            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## get

Returns an MCP Box Snapshot of the workspace or the catalog.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-mcp-box-snapshot" method="get" path="/v1/mcp-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_box_snapshots.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Snapshot ID.                                                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.MCPBoxSnapshot](../../models/mcpboxsnapshot.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames an MCP Box Snapshot or replaces its metadata. Omitted fields keep their current values. What the Snapshot serves does not change. Catalog Snapshots cannot be updated.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-mcp-box-snapshot" method="patch" path="/v1/mcp-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_box_snapshots.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                            | Type                                                                                                                                                                 | Required                                                                                                                                                             | Description                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                 | *str*                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                   | Snapshot ID.                                                                                                                                                         |
| `metadata`                                                                                                                                                           | Dict[str, *str*]                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Replacement customer metadata, or null to clear it. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all. |
| `name`                                                                                                                                                               | *Optional[str]*                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                   | New name.                                                                                                                                                            |
| `retries`                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                  |

### Response

**[models.MCPBoxSnapshot](../../models/mcpboxsnapshot.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 403, 404, 408, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## clone

Copies an MCP Box Snapshot of the caller's workspace into another workspace of its organization, and returns the copy, which is ready. The copy has a new ID and serves what the source serves, with its documents and saved state; the source does not change. The copy records no credentials, because they belong to the source workspace, and no parent Snapshot or build. The API Box Snapshot of the source workspace it was built against is cloned with it, and the copy's api_box_snapshot_id names that copy; a catalog one is kept. An API key may clone into any other workspace of its organization, and a signed-in user into another workspace where they are an admin, as they must be in the source workspace; another workspace returns 403 auth_forbidden, and a target workspace that does not exist 404 workspace_not_found.

### Example Usage

<!-- UsageSnippet language="python" operationID="clone-mcp-box-snapshot" method="post" path="/v1/mcp-box-snapshots/{id}/clone" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.mcp_box_snapshots.clone(id="<id>", target_workspace_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                    | Type                                                                                                                                                                                                                         | Required                                                                                                                                                                                                                     | Description                                                                                                                                                                                                                  |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                                         | *str*                                                                                                                                                                                                                        | :heavy_check_mark:                                                                                                                                                                                                           | ID of the Snapshot to clone.                                                                                                                                                                                                 |
| `target_workspace_id`                                                                                                                                                                                                        | *str*                                                                                                                                                                                                                        | :heavy_check_mark:                                                                                                                                                                                                           | Workspace that receives the clone. It must differ from the source workspace.                                                                                                                                                 |
| `idempotency_key`                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                           | Optional key for retrying this clone safely. A retry with the same key and request returns the first clone. The same key with a different request returns 409 idempotency_conflict. Keys are scoped to the target workspace. |
| `name`                                                                                                                                                                                                                       | *Optional[str]*                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                           | Name for the clone. Omission keeps the source Snapshot's name.                                                                                                                                                               |
| `retries`                                                                                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                                                                                          |

### Response

**[models.MCPBoxSnapshot](../../models/mcpboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 403, 404, 408, 409, 413, 415 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |