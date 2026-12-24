# CloudBoxSnapshots

## Overview

Save a Cloud Box's state as a Cloud Box Snapshot, or use the catalog's. Cloud Boxes start from a ready Snapshot.

### Available Operations

* [list](#list) - List Cloud Box Snapshots
* [delete](#delete) - Delete Cloud Box Snapshot
* [get](#get) - Get Cloud Box Snapshot
* [update](#update) - Update Cloud Box Snapshot

## list

Returns the Snapshots a Cloud Box can start from, the catalog's and the workspace's, newest first. A Snapshot appears once its save has finished.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloud-box-snapshots" method="get" path="/v1/cloud-box-snapshots" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_box_snapshots.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                                                            | Type                                                                                                                                                 | Required                                                                                                                                             | Description                                                                                                                                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `source`                                                                                                                                             | [Optional[models.ListCloudBoxSnapshotsSource]](../../models/listcloudboxsnapshotssource.md)                                                          | :heavy_minus_sign:                                                                                                                                   | Only Snapshots with this source.                                                                                                                     |
| `source_box_id`                                                                                                                                      | *Optional[str]*                                                                                                                                      | :heavy_minus_sign:                                                                                                                                   | Only the Snapshots saved from this Cloud Box.                                                                                                        |
| `metadata`                                                                                                                                           | Dict[str, *str*]                                                                                                                                     | :heavy_minus_sign:                                                                                                                                   | Only Snapshots whose metadata has each given key with the given value, for example metadata[team]=payments.                                          |
| `limit`                                                                                                                                              | *Optional[int]*                                                                                                                                      | :heavy_minus_sign:                                                                                                                                   | Page size. Values below 1 use 50. Values above 200 use 200.                                                                                          |
| `cursor`                                                                                                                                             | *Optional[str]*                                                                                                                                      | :heavy_minus_sign:                                                                                                                                   | Opaque next_cursor value from a previous page.                                                                                                       |
| `status`                                                                                                                                             | *Optional[str]*                                                                                                                                      | :heavy_minus_sign:                                                                                                                                   | coming_soon lists the catalog's Snapshots of clouds that are not available yet. Without it, or with any other value, the list is of ready Snapshots. |
| `retries`                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                     | :heavy_minus_sign:                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                  |

### Response

**[models.ListCloudBoxSnapshotsResponseResponse](../../models/listcloudboxsnapshotsresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## delete

Deletes a saved Snapshot. While a Cloud Box started from it exists, in any status, the response is 409 snapshot_in_use; delete those Cloud Boxes first. A catalog Snapshot cannot be deleted and returns 403 auth_forbidden.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-cloud-box-snapshot" method="delete" path="/v1/cloud-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.cloud_box_snapshots.delete(id="<id>")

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

Returns a Snapshot, including a replaced catalog revision that Cloud Boxes started from it still name in snapshot_id.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-cloud-box-snapshot" method="get" path="/v1/cloud-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_box_snapshots.get(id="<id>")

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

Renames a saved Snapshot or replaces its metadata. Omitted fields keep their current values. A catalog Snapshot cannot be updated and returns 403 auth_forbidden.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-cloud-box-snapshot" method="patch" path="/v1/cloud-box-snapshots/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_box_snapshots.update(id="<id>")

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

**[models.CloudBoxSnapshot](../../models/cloudboxsnapshot.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 403, 404, 408, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |