# CloudBoxes

## Overview

Create Cloud Boxes from Cloud Box Snapshots. Each Cloud Box is a cloud with its own state, reached with standard AWS tools. Stop, start and delete them.

### Available Operations

* [list](#list) - List Cloud Boxes
* [create](#create) - Create Cloud Box
* [delete](#delete) - Delete Cloud Box
* [get](#get) - Get Cloud Box
* [update](#update) - Update Cloud Box
* [list_public_addresses](#list_public_addresses) - List Cloud Box public addresses
* [save](#save) - Save Cloud Box as Snapshot
* [start](#start) - Start Cloud Box
* [stop](#stop) - Stop Cloud Box

## list

Returns the workspace's Cloud Boxes, newest first, without their connections. Results can be filtered by status, Snapshot and metadata. With deleted=true, it returns the Cloud Boxes deleted in the last 14 days instead, each with the status deleted.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloud-boxes" method="get" path="/v1/cloud-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                     | Type                                                                                                          | Required                                                                                                      | Description                                                                                                   |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                      | [Optional[models.ListCloudBoxesStatus]](../../models/listcloudboxesstatus.md)                                 | :heavy_minus_sign:                                                                                            | Only Cloud Boxes with this status.                                                                            |
| `snapshot_id`                                                                                                 | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | Only Cloud Boxes started from this Snapshot.                                                                  |
| `metadata`                                                                                                    | Dict[str, *str*]                                                                                              | :heavy_minus_sign:                                                                                            | Only Cloud Boxes whose metadata has each given key with the given value, for example metadata[team]=payments. |
| `limit`                                                                                                       | *Optional[int]*                                                                                               | :heavy_minus_sign:                                                                                            | Page size. Values below 1 use 50. Values above 200 use 200.                                                   |
| `cursor`                                                                                                      | *Optional[str]*                                                                                               | :heavy_minus_sign:                                                                                            | Opaque next_cursor value from a previous page.                                                                |
| `deleted`                                                                                                     | *Optional[bool]*                                                                                              | :heavy_minus_sign:                                                                                            | List only the Cloud Boxes deleted in the last 14 days, in place of those not deleted.                         |
| `retries`                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                              | :heavy_minus_sign:                                                                                            | Configuration to override the default retry behavior of the client.                                           |

### Response

**[models.ListCloudBoxesResponseResponse](../../models/listcloudboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates a Cloud Box from a ready Cloud Box Snapshot of the workspace or the catalog, and returns it running, with its connection. From a saved Snapshot it restores what the Snapshot captured. A Cloud Box that fails to start returns 500 box_start_failed and is deleted. One that is still starting after about 60 seconds returns 409 box_starting and keeps starting; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-cloud-box" method="post" path="/v1/cloud-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.create(snapshot_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                                                     | Type                                                                                                                                                                                                                                                                                                                                                                                                          | Required                                                                                                                                                                                                                                                                                                                                                                                                      | Description                                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `snapshot_id`                                                                                                                                                                                                                                                                                                                                                                                                 | *str*                                                                                                                                                                                                                                                                                                                                                                                                         | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                                            | A ready Cloud Box Snapshot of the workspace or the catalog.                                                                                                                                                                                                                                                                                                                                                   |
| `idempotency_key`                                                                                                                                                                                                                                                                                                                                                                                             | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                            | Optional key for retrying this create safely. A retry with the same key and request returns the same Cloud Box. The same key with a different request returns 409 idempotency_conflict.                                                                                                                                                                                                                       |
| `allowed_hosts`                                                                                                                                                                                                                                                                                                                                                                                               | List[*str*]                                                                                                                                                                                                                                                                                                                                                                                                   | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                            | The only websites the Cloud Box may connect to, besides Continuous: hostnames such as api.example.com, or *.example.com for every name one label below it. An empty list allows none. Omission keeps the limit of the Cloud Box a saved Snapshot was saved from, and is no limit for a catalog Snapshot. ["*"] is any public website, also from a Snapshot with a limit. Fixed once the Cloud Box is created. |
| `metadata`                                                                                                                                                                                                                                                                                                                                                                                                    | Dict[str, *str*]                                                                                                                                                                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                            | Customer metadata. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all.                                                                                                                                                                                                                                                                           |
| `name`                                                                                                                                                                                                                                                                                                                                                                                                        | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                            | Name for the Cloud Box. Omission generates a name.                                                                                                                                                                                                                                                                                                                                                            |
| `retries`                                                                                                                                                                                                                                                                                                                                                                                                     | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                                            | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                                           |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                                  | Status Code                                 | Content Type                                |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| errors.APIError                             | 400, 401, 402, 404, 408, 409, 413, 415, 429 | application/problem+json                    |
| errors.APIError                             | 500, 503                                    | application/problem+json                    |
| errors.ContinuousDefaultError               | 4XX, 5XX                                    | \*/\*                                       |

## delete

Deletes a Cloud Box in any status, with its credential, and returns once the Cloud Box is gone; what it ran is removed afterwards. Its Snapshots outlive it.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-cloud-box" method="delete" path="/v1/cloud-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.cloud_boxes.delete(id="<id>")

    # Use the SDK ...

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## get

Returns a Cloud Box with its connection: how to reach it with its credential, as environment variables ready to export.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-cloud-box" method="get" path="/v1/cloud-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames a Cloud Box or replaces its metadata, and returns it with its connection. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-cloud-box" method="patch" path="/v1/cloud-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                            | Type                                                                                                                                                                 | Required                                                                                                                                                             | Description                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                 | *str*                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                   | Cloud Box ID.                                                                                                                                                        |
| `metadata`                                                                                                                                                           | Dict[str, *str*]                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Replacement customer metadata, or null to clear it. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all. |
| `name`                                                                                                                                                               | *Optional[str]*                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                   | New name.                                                                                                                                                            |
| `retries`                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                  |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 408, 413, 415  | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## list_public_addresses

Returns the public address of each of the Cloud Box's internet-facing resources, such as an internet-facing load balancer, sorted by route. A stopped Cloud Box lists those it had when it stopped; they answer once it is started.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloud-box-public-addresses" method="get" path="/v1/cloud-boxes/{id}/public-addresses" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.list_public_addresses(id="<id>", limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size. Values below 1 use 50. Values above 200 use 200.         |
| `cursor`                                                            | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Opaque next_cursor value from a previous page.                      |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListCloudBoxPublicAddressesResponseResponse](../../models/listcloudboxpublicaddressesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## save

Saves a Cloud Box as a Cloud Box Snapshot, and returns the Snapshot once it is ready. The Snapshot outlives the Cloud Box. A running Cloud Box keeps running. A stopped Cloud Box's Snapshot keeps the state its stop saved, and a stopping one's is ready once the stop ends. A stopped Cloud Box with no saved state returns 409 box_state_lost, a starting one 409 box_starting, and one whose stop cannot be saved yet 409 box_stopped. A Snapshot deleted while it is being saved returns 404 snapshot_not_found. A save that fails returns 500 save_failed; to save again, send a new Idempotency-Key, because the same key keeps returning that failure. A save still running after about 60 seconds returns 409 save_in_progress and keeps running; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-cloud-box" method="post" path="/v1/cloud-boxes/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.save(id="<id>")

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

**[models.CloudBoxSnapshot](../../models/cloudboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 429 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## start

Starts a stopped Cloud Box from the state its stop saved, and returns it running, with its connection. A running Cloud Box is returned as it is, and a starting one once it runs. A stopping Cloud Box returns 409 box_stopping. A Cloud Box that fails to start returns 500 box_start_failed and is stopped again. One that is still starting after about 60 seconds returns 409 box_starting; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-cloud-box" method="post" path="/v1/cloud-boxes/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.start(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 402, 404, 409, 429       | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## stop

Stops a running Cloud Box and returns it stopped, with its connection: its state is saved and its runtime released, after which it no longer counts toward the workspace's limit of running Cloud Boxes. A stopped Cloud Box is returned as it is, and a stopping one once it is stopped. A starting Cloud Box returns 409 box_starting. One that is still stopping after about 60 seconds returns 409 box_stopping; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-cloud-box" method="post" path="/v1/cloud-boxes/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.cloud_boxes.stop(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |