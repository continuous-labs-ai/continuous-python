# ApiBoxSnapshots

## Overview

API Box Snapshots are what API Boxes start from: the catalog's, a build's, or a saved API Box.

### Available Operations

* [list](#list) - List API Box Snapshots
* [delete](#delete) - Delete API Box Snapshot
* [get](#get) - Get API Box Snapshot
* [update](#update) - Update API Box Snapshot
* [clone](#clone) - Clone API Box Snapshot
* [get_model](#get_model) - Get API Box Snapshot model

## list

Returns the workspace's API Box Snapshots and the catalog's, newest first. Results can be filtered by source, by the Box a Snapshot was saved from, and by metadata.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-api-box-snapshots" method="get" path="/v1/api-box-snapshots" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_snapshots.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `source`                                                                                                    | [Optional[models.ListAPIBoxSnapshotsSource]](../../models/listapiboxsnapshotssource.md)                     | :heavy_minus_sign:                                                                                          | Only Snapshots with this source.                                                                            |
| `source_box_id`                                                                                             | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Only the Snapshots saved from this Box.                                                                     |
| `metadata`                                                                                                  | Dict[str, *str*]                                                                                            | :heavy_minus_sign:                                                                                          | Only Snapshots whose metadata has each given key with the given value, for example metadata[team]=payments. |
| `limit`                                                                                                     | *Optional[int]*                                                                                             | :heavy_minus_sign:                                                                                          | Page size. Values below 1 use 50. Values above 200 use 200.                                                 |
| `cursor`                                                                                                    | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Opaque next_cursor value from a previous page.                                                              |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.ListAPIBoxSnapshotsResponseResponse](../../models/listapiboxsnapshotsresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## delete

Deletes an API Box Snapshot. One that API Boxes started from returns 409 snapshot_in_use; delete those API Boxes first. One that Web Box or MCP Box Snapshots are built on returns 409 snapshot_has_children; delete those Snapshots first. Builds on it that failed or were canceled are deleted with it. While a build that starts from it runs, it returns 409 snapshot_build_running; retry after the build ends. Catalog Snapshots cannot be deleted.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-api-box-snapshot" method="delete" path="/v1/api-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.api_box_snapshots.delete(id="<id>")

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

Returns an API Box Snapshot of the workspace or the catalog.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-api-box-snapshot" method="get" path="/v1/api-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_snapshots.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Snapshot ID.                                                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.APIBoxSnapshot](../../models/apiboxsnapshot.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames an API Box Snapshot or replaces its metadata. Omitted fields keep their current values. What the Snapshot serves does not change. Catalog Snapshots cannot be updated.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-api-box-snapshot" method="patch" path="/v1/api-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_snapshots.update(id="<id>")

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

**[models.APIBoxSnapshot](../../models/apiboxsnapshot.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 403, 404, 408, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## clone

Copies an API Box Snapshot of the caller's workspace into another workspace of its organization, and returns the copy, which is ready. The copy has a new ID and serves what the source serves, with its documents and saved state; the source does not change. The copy records no credentials, because they belong to the source workspace, and no parent Snapshot or build. An API key may clone into any other workspace of its organization, and a signed-in user into another workspace where they are an admin, as they must be in the source workspace; another workspace returns 403 auth_forbidden, and a target workspace that does not exist 404 workspace_not_found.

### Example Usage

<!-- UsageSnippet language="python" operationID="clone-api-box-snapshot" method="post" path="/v1/api-box-snapshots/{id}/clone" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_snapshots.clone(id="<id>", target_workspace_id="<id>")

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

**[models.APIBoxSnapshot](../../models/apiboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 403, 404, 408, 409, 413, 415 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## get_model

Returns the schema of the data a ready Snapshot's API Boxes hold: its entities, each with its fields and key, and the relations between them. No API Box needs to run. A Snapshot built before the data model returns 409 box_rebuild_required. The response carries an ETag; a request whose If-None-Match names it returns 304 with no body.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-api-box-snapshot-model" method="get" path="/v1/api-box-snapshots/{id}/model" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_snapshots.get_model(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                             | Type                                                                                  | Required                                                                              | Description                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `id`                                                                                  | *str*                                                                                 | :heavy_check_mark:                                                                    | Snapshot ID.                                                                          |
| `if_none_match`                                                                       | *Optional[str]*                                                                       | :heavy_minus_sign:                                                                    | ETags of copies the client holds. When one matches, the response is 304 with no body. |
| `retries`                                                                             | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                      | :heavy_minus_sign:                                                                    | Configuration to override the default retry behavior of the client.                   |

### Response

**[models.GetAPIBoxSnapshotModelResponse](../../models/getapiboxsnapshotmodelresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |