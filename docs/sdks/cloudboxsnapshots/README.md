# CloudboxSnapshots

## Overview

Save a Cloud Box's state as a Cloud Box Snapshot, or use the catalog's. Cloud Boxes start from a ready Snapshot.

### Available Operations

* [list](#list) - List Cloud Box Snapshots
* [delete](#delete) - Delete Cloud Box Snapshot
* [get](#get) - Get Cloud Box Snapshot
* [update](#update) - Update Cloud Box Snapshot

## list

Returns the Snapshots a Cloud Box can start from, the catalog's and the workspace's, newest first.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloudbox-snapshots" method="get" path="/v1/cloudbox-snapshots" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudbox_snapshots.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                                                                                                  | Type                                                                                                                                                                                       | Required                                                                                                                                                                                   | Description                                                                                                                                                                                |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `source_box_id`                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Optional filter for the Snapshots saved from this Cloud Box.                                                                                                                               |
| `status`                                                                                                                                                                                   | [Optional[models.ListCloudboxSnapshotsStatus]](../../models/listcloudboxsnapshotsstatus.md)                                                                                                | :heavy_minus_sign:                                                                                                                                                                         | Optional status filter.                                                                                                                                                                    |
| `source`                                                                                                                                                                                   | [Optional[models.ListCloudboxSnapshotsSource]](../../models/listcloudboxsnapshotssource.md)                                                                                                | :heavy_minus_sign:                                                                                                                                                                         | Optional source filter.                                                                                                                                                                    |
| `metadata`                                                                                                                                                                                 | *Optional[str]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Only Snapshots whose metadata contains this JSON object, for example {"commit":"4f2a9c1"}. A key matches when its value is equal; a nested object matches when it contains the given keys. |
| `limit`                                                                                                                                                                                    | *Optional[int]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Page size. Values below 1 use 50. Values above 200 use 200.                                                                                                                                |
| `cursor`                                                                                                                                                                                   | *Optional[str]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                         | Opaque next_cursor value from a previous page.                                                                                                                                             |
| `retries`                                                                                                                                                                                  | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                         | Configuration to override the default retry behavior of the client.                                                                                                                        |

### Response

**[models.ListCloudboxSnapshotsResponseResponse](../../models/listcloudboxsnapshotsresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 422                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## delete

Deletes a saved Snapshot. While a Cloud Box started from it exists, in any status, the response is 409 cloudbox_snapshot_in_use, which counts those Cloud Boxes; delete them first. A creating Snapshot is deleted at once, and its save is discarded when it ends. A catalog Snapshot cannot be deleted and returns 403 auth_forbidden.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-cloudbox-snapshot" method="delete" path="/v1/cloudbox-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    c_client.cloudbox_snapshots.delete(id="<id>")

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

Returns a Snapshot.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-cloudbox-snapshot" method="get" path="/v1/cloudbox-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudbox_snapshots.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Snapshot ID.                                                        |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CloudBoxSnapshot](../../models/cloudboxsnapshot.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Updates a saved Snapshot. Omitted fields keep their current values. A catalog Snapshot cannot be updated and returns 403 auth_forbidden.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-cloudbox-snapshot" method="patch" path="/v1/cloudbox-snapshots/{id}" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudbox_snapshots.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                    | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `id`                                                                                         | *str*                                                                                        | :heavy_check_mark:                                                                           | Snapshot ID.                                                                                 |
| `metadata`                                                                                   | *Optional[Any]*                                                                              | :heavy_minus_sign:                                                                           | Replacement customer JSON metadata, up to 16 KiB and 64 nesting levels, or null to clear it. |
| `name`                                                                                       | *Optional[str]*                                                                              | :heavy_minus_sign:                                                                           | New Snapshot name.                                                                           |
| `retries`                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                             | :heavy_minus_sign:                                                                           | Configuration to override the default retry behavior of the client.                          |

### Response

**[models.CloudBoxSnapshot](../../models/cloudboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 403, 404, 408, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |