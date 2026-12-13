# Webboxes

## Overview

Start Web Boxes from Web Box Snapshots. Each Web Box serves its Snapshot's web app at a host of its own, with its own state, in real time. Stop, start and delete them.

### Available Operations

* [list](#list) - List Web Boxes
* [create](#create) - Create Web Box
* [delete](#delete) - Delete Web Box
* [get](#get) - Get Web Box
* [update](#update) - Update Web Box
* [import_files](#import_files) - Import Web Box files
* [list_records](#list_records) - List Web Box records
* [import_records](#import_records) - Import Web Box records
* [list_record_counts](#list_record_counts) - List Web Box record counts
* [save_snapshot](#save_snapshot) - Save Web Box as Snapshot
* [start](#start) - Start Web Box
* [list_steps](#list_steps) - List Web Box steps
* [stop](#stop) - Stop Web Box

## list

Returns the workspace's Web Boxes, newest first. Results can be filtered by status and Snapshot. With deleted=true, it returns the Web Boxes deleted in the last 14 days instead.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-webboxes" method="get" path="/v1/webbox" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                                                                                                 | Type                                                                                                                                                                                      | Required                                                                                                                                                                                  | Description                                                                                                                                                                               |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                                                                                                  | [Optional[models.ListWebboxesStatus]](../../models/listwebboxesstatus.md)                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                        | Only Web Boxes with this status.                                                                                                                                                          |
| `snapshot_id`                                                                                                                                                                             | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Only Web Boxes started from this Snapshot.                                                                                                                                                |
| `metadata`                                                                                                                                                                                | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Only Web Boxes whose metadata contains this JSON object, for example {"team":"payments"}. A key matches when its value is equal; a nested object matches when it contains the given keys. |
| `limit`                                                                                                                                                                                   | *Optional[int]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Page size. Values below 1 use 50. Values above 200 use 200.                                                                                                                               |
| `cursor`                                                                                                                                                                                  | *Optional[str]*                                                                                                                                                                           | :heavy_minus_sign:                                                                                                                                                                        | Opaque next_cursor value from a previous page.                                                                                                                                            |
| `deleted`                                                                                                                                                                                 | *Optional[bool]*                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                        | List only the Web Boxes deleted in the last 14 days, each with when it was deleted, in place of those not deleted.                                                                        |
| `retries`                                                                                                                                                                                 | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                        | Configuration to override the default retry behavior of the client.                                                                                                                       |

### Response

**[models.ListWebboxesResponseResponse](../../models/listwebboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 422                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates a Web Box from a ready Web Box Snapshot and starts it. It returns at once with status starting; get the Web Box until it is running. Open its url in a browser: the app is served at a host of its own, open to anyone with the URL. Each Web Box has its own state, and runs in real time. From a Snapshot built on an API Box Snapshot, it also creates a new API Box, named in apibox_id, and the Web Box fronts it: the API Box owns the state and the runtime, and the web app and the API read and write the same data. Each of the two Boxes counts toward the Box quota.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-webbox" method="post" path="/v1/webbox" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.create(snapshot_id="wbs_01J8Z5X4K70000000000000005", name="crm-sandbox")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                   | Type                                                                                                                                                                                                                        | Required                                                                                                                                                                                                                    | Description                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `snapshot_id`                                                                                                                                                                                                               | *str*                                                                                                                                                                                                                       | :heavy_check_mark:                                                                                                                                                                                                          | A ready Web Box Snapshot of the workspace or the catalog.                                                                                                                                                                   |
| `idempotency_key`                                                                                                                                                                                                           | *Optional[str]*                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                          | Optional key for retrying this create safely. A retry with the same key and request returns the same Web Box. The same key with a different request returns 409 idempotency_conflict.                                       |
| `include_sample_data`                                                                                                                                                                                                       | *Optional[bool]*                                                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                          | Start with the Snapshot's sample data: a realistic account loaded on top of its seed before the first request. Defaults to false, a brand-new workspace. Requires a Snapshot that carries sample data; see its composition. |
| `metadata`                                                                                                                                                                                                                  | *Optional[Any]*                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                          | Customer JSON metadata, up to 16 KiB and 64 nesting levels.                                                                                                                                                                 |
| `name`                                                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                          | Name for the Web Box. Omission generates a name.                                                                                                                                                                            |
| `retries`                                                                                                                                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                          | Configuration to override the default retry behavior of the client.                                                                                                                                                         |

### Response

**[models.CreateWebBoxResponse](../../models/createwebboxresponse.md)**

### Errors

| Error Type                                  | Status Code                                 | Content Type                                |
| ------------------------------------------- | ------------------------------------------- | ------------------------------------------- |
| errors.APIError                             | 400, 401, 404, 408, 409, 413, 415, 422, 429 | application/problem+json                    |
| errors.APIError                             | 500, 503                                    | application/problem+json                    |
| errors.ContinuousDefaultError               | 4XX, 5XX                                    | \*/\*                                       |

## delete

Deletes a Web Box, running or stopped, with its state. Its runtime is released after the response. A Web Box that fronts an API Box is deleted with that API Box and its state. While an MCP Box fronts the API Box, the delete removes the Web Box and returns 409 apibox_in_use: delete the MCP Box, then send the delete again.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-webbox" method="delete" path="/v1/webbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    c_client.webboxes.delete(id="<id>")

    # Use the SDK ...

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Web Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## get

Returns a Web Box, its status and its connection: the URL that opens its app, whether it is running or stopped. The app answers only while the Web Box is running.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-webbox" method="get" path="/v1/webbox/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Web Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.GetWebBoxResponse](../../models/getwebboxresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames a Web Box or replaces its metadata. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-webbox" method="patch" path="/v1/webbox/{id}" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                    | Type                                                                                         | Required                                                                                     | Description                                                                                  |
| -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `id`                                                                                         | *str*                                                                                        | :heavy_check_mark:                                                                           | Web Box ID.                                                                                  |
| `metadata`                                                                                   | *Optional[Any]*                                                                              | :heavy_minus_sign:                                                                           | Replacement customer JSON metadata, up to 16 KiB and 64 nesting levels, or null to clear it. |
| `name`                                                                                       | *Optional[str]*                                                                              | :heavy_minus_sign:                                                                           | New name.                                                                                    |
| `retries`                                                                                    | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                             | :heavy_minus_sign:                                                                           | Configuration to override the default retry behavior of the client.                          |

### Response

**[models.WebBox](../../models/webbox.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 413, 415, 422 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## import_files

Stores files on a running Web Box's disk, outside its records, all or none. Import the files first, then records whose file fields name them by ref; an import of records that names a file the Web Box does not hold is refused at that record. A file whose content does not have its sha256 writes nothing and returns 422 validation with each problem by JSON pointer in records.issues. It returns 409 webbox_stopped while the Web Box is not running, 409 webbox_rebuild_required when its Snapshot was built before the data model or its runtime cannot import files, 409 webbox_customer_hosted when it is served at an edge that cannot import files yet, 409 files_unavailable when the Web Box keeps no files, such as one started before its environment could keep them, 409 files_limit when the files are over the Web Box's limits, and 413 payload_too_large for a request over 16 MiB.

### Example Usage

<!-- UsageSnippet language="python" operationID="import-webbox-files" method="post" path="/v1/webbox/{id}/files" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.import_files(id="<id>", files=[])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Box ID.                                                             |
| `files`                                                             | List[[models.ImportFile](../../models/importfile.md)]               | :heavy_check_mark:                                                  | The files to store, each with the SHA-256 of its bytes.             |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.BoxFilesImport](../../models/boxfilesimport.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## list_records

Lists the records of one entity of a running Web Box's model, in key order. Each record has the entity's fields. It returns 409 webbox_stopped while the Web Box is not running, and 409 webbox_rebuild_required when its Snapshot was built before the data model.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-webbox-records" method="get" path="/v1/webbox/{id}/records" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.list_records(id="<id>", entity="<value>", limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Box ID.                                                             |
| `entity`                                                            | *str*                                                               | :heavy_check_mark:                                                  | Name of an entity of the Box's model.                               |
| `cursor`                                                            | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Opaque next_cursor value from a previous page.                      |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size. Values below 1 use 50. Values above 200 use 200.         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListWebboxRecordsResponse](../../models/listwebboxrecordsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 409, 422       | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## import_records

Imports records into a running Web Box's model, as one step labelled Import records. Every record is checked against its Snapshot's model first: its fields and their types and allowed values, its key, and each relation, which names a record of the import or of the Web Box. A refused record writes nothing and returns 422 validation with each problem by JSON pointer in records.issues. An entity whose model marks it injectable false cannot be imported. With actor, the Web Box acts as that record from this step on, and an actor that names no record, or one no actor can be, is refused at /actor. It returns 409 webbox_stopped while the Web Box is not running, 409 webbox_rebuild_required when its Snapshot was built before the data model or its runtime cannot import or cannot take actor, 409 webbox_customer_hosted when it is served at an edge that cannot import yet, such as one in its workspace's own cloud, and 413 payload_too_large for an import over 16 MiB while the Web Box is served at its environment's edge.

### Example Usage

<!-- UsageSnippet language="python" operationID="import-webbox-records" method="post" path="/v1/webbox/{id}/records" example="bad_request_body" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.import_records(id="<id>", entities={

    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                              | Type                                                                                                                                                                                                                                                                                                                                                                                   | Required                                                                                                                                                                                                                                                                                                                                                                               | Description                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                                                                                                                                                                                                   | *str*                                                                                                                                                                                                                                                                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                     | Box ID.                                                                                                                                                                                                                                                                                                                                                                                |
| `entities`                                                                                                                                                                                                                                                                                                                                                                             | Dict[str, List[Dict[str, *Any*]]]                                                                                                                                                                                                                                                                                                                                                      | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                     | Each entity's records, by entity name, at most 1000 of each, in the form the entity's model gives and its records list.                                                                                                                                                                                                                                                                |
| `actor`                                                                                                                                                                                                                                                                                                                                                                                | [Optional[models.ImportRecordsActor]](../../models/importrecordsactor.md)                                                                                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | N/A                                                                                                                                                                                                                                                                                                                                                                                    |
| `mode`                                                                                                                                                                                                                                                                                                                                                                                 | [Optional[models.Mode]](../../models/mode.md)                                                                                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | merge, the default, writes each record in place of the record of its key and keeps the others; replace first removes each record of an entity the import names whose key no record of the import holds, then writes the records as merge does. An import that would remove the record of the Box's default actor is refused, unless it includes that record or names another in actor. |
| `time`                                                                                                                                                                                                                                                                                                                                                                                 | [Optional[models.ImportRecordsTime]](../../models/importrecordstime.md)                                                                                                                                                                                                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | N/A                                                                                                                                                                                                                                                                                                                                                                                    |
| `retries`                                                                                                                                                                                                                                                                                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                    |

### Response

**[models.BoxRecordsImport](../../models/boxrecordsimport.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## list_record_counts

Returns how many records of each entity of its model a running Web Box holds, in one reply. Its Snapshot's model gives the entities' fields and relations. It returns 409 webbox_stopped while the Web Box is not running, and 409 webbox_rebuild_required when its Snapshot was built before the data model.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-webbox-record-counts" method="get" path="/v1/webbox/{id}/records/counts" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.list_record_counts(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Box ID.                                                             |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.BoxRecordCounts](../../models/boxrecordcounts.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## save_snapshot

Saves a running Web Box's app, and its state when the save starts, as a Web Box Snapshot. The Web Box keeps running and serving while its state freezes, and a paused one is woken. The response returns the Snapshot ready when the save finishes within about 20 seconds, else building; get the Snapshot until it is ready or failed. A failed save has the error code save_failed, or state_too_large for a state over the 1 GiB state limit. Web Boxes created from the Snapshot start with the saved state instead of a new workspace, so they refuse include_sample_data. The Snapshot outlives the Web Box. A starting Web Box returns 409 webbox_starting; a stopping or stopped one returns 409 webbox_stopped; one whose runtime cannot save its state returns 409 webbox_rebuild_required; one whose state another save is freezing returns 409 webbox_save_in_progress. A Web Box that fronts an API Box saves a pair, both ready or neither: a new API Box Snapshot with the API Box's state when the save starts, and the Web Box Snapshot, whose apibox_snapshot_id names it. The API Box must be running: a starting one returns 409 apibox_starting, and a stopping or stopped one 409 apibox_stopped. A Web Box created from the Web Box Snapshot starts with the saved state.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-webbox-snapshot" method="post" path="/v1/webbox/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.save_snapshot(id="<id>")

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

**[models.WebBoxSnapshot](../../models/webboxsnapshot.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 422 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## start

Starts a stopped Web Box from the state its stop saved, and returns at once with status starting. A running, starting or stopping Web Box returns 409 webbox_not_stopped. A Web Box that fronts an API Box also starts that API Box when it is stopped, and reads running once its page can load; a stopping API Box returns 409 apibox_not_stopped.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-webbox" method="post" path="/v1/webbox/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.start(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Web Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.WebBox](../../models/webbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409, 429            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## list_steps

Lists the Web Box's steps in order. Each request that changed state is one step; a request that only reads registers none. A Web Box that is not running returns 409 webbox_stopped.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-webbox-steps" method="get" path="/v1/webbox/{id}/steps" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.list_steps(id="<id>", limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Web Box ID.                                                         |
| `cursor`                                                            | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Opaque next_cursor value from a previous page.                      |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size. Values below 1 use 50. Values above 200 use 200.         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListWebboxStepsResponse](../../models/listwebboxstepsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 409, 422       | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## stop

Stops a running Web Box: it saves its state, and releases its runtime. It returns at once with status stopping; get the Web Box until it is stopped. A stopped Web Box is returned unchanged; a starting one returns 409 webbox_starting. A Web Box that fronts an API Box also stops that API Box, which saves the state, unless another Web Box or MCP Box in front of it is starting or running.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-webbox" method="post" path="/v1/webbox/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key_auth=os.getenv("CONTINUOUS_API_KEY_AUTH", ""),
) as c_client:

    res = c_client.webboxes.stop(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Web Box ID.                                                         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.WebBox](../../models/webbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |