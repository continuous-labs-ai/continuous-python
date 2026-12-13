# Cloudboxes

## Overview

Create Cloud Boxes from Cloud Box Snapshots. Each Cloud Box is an AWS-compatible environment with its own state, reached with standard AWS tools. Stop, start and delete them.

### Available Operations

* [list](#list) - List Cloud Boxes
* [create](#create) - Create Cloud Box
* [delete](#delete) - Delete Cloud Box
* [get](#get) - Get Cloud Box
* [update](#update) - Update Cloud Box
* [list_public_addresses](#list_public_addresses) - List Cloud Box public addresses
* [save_snapshot](#save_snapshot) - Save Cloud Box as Snapshot
* [start](#start) - Start Cloud Box
* [stop](#stop) - Stop Cloud Box

## list

Returns the workspace's Cloud Boxes, newest first. With deleted=true, it returns the Cloud Boxes deleted in the last 14 days instead.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloudboxes" method="get" path="/v1/cloudbox" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                                                                                                   | Type                                                                                                                                                                                        | Required                                                                                                                                                                                    | Description                                                                                                                                                                                 |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                                                                                                    | [Optional[models.ListCloudboxesStatus]](../../models/listcloudboxesstatus.md)                                                                                                               | :heavy_minus_sign:                                                                                                                                                                          | Optional status filter.                                                                                                                                                                     |
| `snapshot_id`                                                                                                                                                                               | *Optional[str]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                          | Optional filter for the Cloud Boxes started from this Snapshot.                                                                                                                             |
| `metadata`                                                                                                                                                                                  | *Optional[str]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                          | Only Cloud Boxes whose metadata contains this JSON object, for example {"team":"payments"}. A key matches when its value is equal; a nested object matches when it contains the given keys. |
| `deleted`                                                                                                                                                                                   | *Optional[bool]*                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                          | List only the Cloud Boxes deleted in the last 14 days, each with when it was deleted, in place of those not deleted.                                                                        |
| `limit`                                                                                                                                                                                     | *Optional[int]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                          | Page size. Values below 1 use 50. Values above 200 use 200.                                                                                                                                 |
| `cursor`                                                                                                                                                                                    | *Optional[str]*                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                          | Opaque next_cursor value from a previous page.                                                                                                                                              |
| `retries`                                                                                                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                          | Configuration to override the default retry behavior of the client.                                                                                                                         |

### Response

**[models.ListCloudboxesResponseResponse](../../models/listcloudboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 422                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates a Cloud Box from a ready Snapshot and returns it once it is running, with its connection. From a saved Snapshot it restores what the Snapshot captured. A Cloud Box still starting after about a minute answers 409 cloudbox_starting and goes on starting; send the same create with the same Idempotency-Key to wait for it again. A Cloud Box that fails to start is deleted, and the create answers 409 cloudbox_start_failed, as does the same create sent again with the same Idempotency-Key; create it again with a new key.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-cloudbox" method="post" path="/v1/cloudbox" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.create(snapshot_id="bxs_01J8Z5X4K70000000000000009", metadata={
        "run_id": "run_123",
    }, name="orders-stack")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                    | Type                                                                                                                                                                                                                                                         | Required                                                                                                                                                                                                                                                     | Description                                                                                                                                                                                                                                                  |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `snapshot_id`                                                                                                                                                                                                                                                | *str*                                                                                                                                                                                                                                                        | :heavy_check_mark:                                                                                                                                                                                                                                           | ID of a ready Snapshot. A Cloud Box from a saved Snapshot keeps the account of the Cloud Box it was saved from.                                                                                                                                              |
| `idempotency_key`                                                                                                                                                                                                                                            | *Optional[str]*                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                           | Optional key for retrying this create safely. A retry with the same key and request returns the original result with its status; the same key with a different request returns 409 idempotency_conflict. Without a key, each request creates a new resource. |
| `metadata`                                                                                                                                                                                                                                                   | *Optional[Any]*                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                           | Customer JSON metadata, up to 16 KiB and 64 nesting levels. Omission uses null.                                                                                                                                                                              |
| `name`                                                                                                                                                                                                                                                       | *Optional[str]*                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                           | Cloud Box name. Omission generates a name.                                                                                                                                                                                                                   |
| `retries`                                                                                                                                                                                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                                                           | Configuration to override the default retry behavior of the client.                                                                                                                                                                                          |

### Response

**[models.CreateCloudBoxResponse](../../models/createcloudboxresponse.md)**

### Errors

| Error Type                                  | Status Code                                 | Content Type                                |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| errors.APIError                             | 400, 401, 404, 408, 409, 413, 415, 422, 429 | application/problem+json                    |
| errors.APIError                             | 500, 503                                    | application/problem+json                    |
| errors.ContinuousDefaultError               | 4XX, 5XX                                    | \*/\*                                       |

## delete

Deletes a Cloud Box in any status, with its credential, and returns once the Cloud Box is gone; what it ran is removed afterwards. Its Snapshots outlive it, and an in-flight one finishes after the Cloud Box is gone.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-cloudbox" method="delete" path="/v1/cloudbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    c_client.cloudboxes.delete(id="<id>")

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

<!-- UsageSnippet language="python" operationID="get-cloudbox" method="get" path="/v1/cloudbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetCloudBoxResponse](../../models/getcloudboxresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames a Cloud Box or replaces its metadata. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-cloudbox" method="patch" path="/v1/cloudbox/{id}" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                    | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `id`                                                                                         | *str*                                                                                        | :heavy_check_mark:                                                                           | Cloud Box ID.                                                                                |
| `metadata`                                                                                   | *Optional[Any]*                                                                              | :heavy_minus_sign:                                                                           | Replacement customer JSON metadata, up to 16 KiB and 64 nesting levels, or null to clear it. |
| `name`                                                                                       | *Optional[str]*                                                                              | :heavy_minus_sign:                                                                           | New Cloud Box name.                                                                          |
| `retries`                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                             | :heavy_minus_sign:                                                                           | Configuration to override the default retry behavior of the client.                          |

### Response

**[models.CloudBox](../../models/cloudbox.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 413, 415, 422 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## list_public_addresses

Returns the public address of each of the Cloud Box's internet-facing resources, such as an internet-facing load balancer, as AWS gives one a public DNS name. A stopped Cloud Box lists those it had when it stopped; they answer once it is started.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-cloudbox-public-addresses" method="get" path="/v1/cloudbox/{id}/public-addresses" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.list_public_addresses(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListCloudBoxPublicAddressesResponse](../../models/listcloudboxpublicaddressesresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## save_snapshot

Saves a Cloud Box as a Snapshot. A running or idle Cloud Box's Snapshot returns with status creating; read it until it is ready or failed. A stopped Cloud Box's Snapshot keeps the state the stop saved and returns ready; a stopping one's returns creating and is ready once the stop ends. A stopped Cloud Box with no saved state answers 409 cloudbox_state_lost. The Snapshot outlives the Cloud Box.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-cloudbox-snapshot" method="post" path="/v1/cloudbox/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.save_snapshot(id="<id>")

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

**[models.CloudBoxSnapshot](../../models/cloudboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## start

Restores a stopped Cloud Box from its saved state and returns it starting, with its connection. Read a starting Cloud Box until it is running; one that cannot be restored is stopped again with error set. A workspace at its limit of running Cloud Boxes returns 429 box_quota_exceeded. A running, starting or stopping Cloud Box returns 409 cloudbox_not_stopped.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-cloudbox" method="post" path="/v1/cloudbox/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.start(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Cloud Box ID.                                                       |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetCloudBoxResponse](../../models/getcloudboxresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409, 429            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## stop

Saves the Cloud Box's state, after which it no longer counts toward the workspace's limit of running Cloud Boxes. The response returns once the stop is accepted, with status stopping; read the Cloud Box until it is stopped. A Cloud Box whose state cannot be saved returns to its earlier status. Stopping a stopping or stopped Cloud Box returns it unchanged. A starting Cloud Box answers 409 cloudbox_starting; delete it to cut its start short.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-cloudbox" method="post" path="/v1/cloudbox/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.cloudboxes.stop(id="<id>")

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