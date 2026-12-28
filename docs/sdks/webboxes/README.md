# WebBoxes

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
* [save](#save) - Save Web Box as Snapshot
* [start](#start) - Start Web Box
* [list_steps](#list_steps) - List Web Box steps
* [stop](#stop) - Stop Web Box

## list

Returns the workspace's Web Boxes, newest first, without their connections. Results can be filtered by status, Snapshot and metadata. With deleted=true, it returns the Web Boxes deleted in the last 14 days instead, each with the status deleted.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-web-boxes" method="get" path="/v1/web-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                                                   | Type                                                                                                        | Required                                                                                                    | Description                                                                                                 |
| ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| `status`                                                                                                    | [Optional[models.ListWebBoxesStatus]](../../models/listwebboxesstatus.md)                                   | :heavy_minus_sign:                                                                                          | Only Web Boxes with this status.                                                                            |
| `snapshot_id`                                                                                               | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Only Web Boxes started from this Snapshot.                                                                  |
| `metadata`                                                                                                  | Dict[str, *str*]                                                                                            | :heavy_minus_sign:                                                                                          | Only Web Boxes whose metadata has each given key with the given value, for example metadata[team]=payments. |
| `limit`                                                                                                     | *Optional[int]*                                                                                             | :heavy_minus_sign:                                                                                          | Page size. Values below 1 use 50. Values above 200 use 200.                                                 |
| `cursor`                                                                                                    | *Optional[str]*                                                                                             | :heavy_minus_sign:                                                                                          | Opaque next_cursor value from a previous page.                                                              |
| `deleted`                                                                                                   | *Optional[bool]*                                                                                            | :heavy_minus_sign:                                                                                          | List only the Web Boxes deleted in the last 14 days, in place of those not deleted.                         |
| `retries`                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                            | :heavy_minus_sign:                                                                                          | Configuration to override the default retry behavior of the client.                                         |

### Response

**[models.ListWebBoxesResponseResponse](../../models/listwebboxesresponseresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Creates a Web Box from a ready Web Box Snapshot of the workspace or the catalog, and returns it running, with its connection. Open the connection's url in a browser: the app is served at a host of its own, open to anyone with the URL. From a Snapshot built on an API Box Snapshot, it also creates a new API Box, named in api_box_id, and the Web Box is in front of it: the API Box owns the state and the runtime, and the web app and the API read and write the same data. Each of the two Boxes counts toward the Box quota. A Web Box that fails to start returns 500 box_start_failed and is deleted, with the API Box the create made. One that is still starting after about 60 seconds returns 409 box_starting and keeps starting; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-web-box" method="post" path="/v1/web-boxes" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.create(snapshot_id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                   | Type                                                                                                                                                                                                                        | Required                                                                                                                                                                                                                    | Description                                                                                                                                                                                                                 |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `snapshot_id`                                                                                                                                                                                                               | *str*                                                                                                                                                                                                                       | :heavy_check_mark:                                                                                                                                                                                                          | A ready Web Box Snapshot of the workspace or the catalog.                                                                                                                                                                   |
| `idempotency_key`                                                                                                                                                                                                           | *Optional[str]*                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                          | Optional key for retrying this create safely. A retry with the same key and request returns the same Web Box. The same key with a different request returns 409 idempotency_conflict.                                       |
| `include_sample_data`                                                                                                                                                                                                       | *Optional[bool]*                                                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                          | Start with the Snapshot's sample data: a realistic account loaded on top of its seed before the first request. Defaults to false, a brand-new workspace. Requires a Snapshot that carries sample data; see its composition. |
| `metadata`                                                                                                                                                                                                                  | Dict[str, *str*]                                                                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                          | Customer metadata. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all.                                                                                         |
| `name`                                                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                                             | :heavy_minus_sign:                                                                                                                                                                                                          | Name for the Web Box. Omission generates a name.                                                                                                                                                                            |
| `retries`                                                                                                                                                                                                                   | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                            | :heavy_minus_sign:                                                                                                                                                                                                          | Configuration to override the default retry behavior of the client.                                                                                                                                                         |

### Response

**[models.WebBox](../../models/webbox.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 429 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## delete

Deletes a Web Box, running or stopped, with its state. Its runtime is released after the response. A Web Box in front of an API Box its create made is deleted with that API Box and its state. While an MCP Box is in front of the API Box, the delete removes the Web Box and returns 409 box_in_use: delete the MCP Box, then send the delete again.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-web-box" method="delete" path="/v1/web-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.web_boxes.delete(id="<id>")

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

Returns a Web Box with its connection, whether it is running or stopped. Its app answers only while it is running.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-web-box" method="get" path="/v1/web-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.get(id="<id>")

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
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## update

Renames a Web Box or replaces its metadata, and returns it with its connection. Omitted fields keep their current values.

### Example Usage

<!-- UsageSnippet language="python" operationID="update-web-box" method="patch" path="/v1/web-boxes/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.update(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                            | Type                                                                                                                                                                 | Required                                                                                                                                                             | Description                                                                                                                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                 | *str*                                                                                                                                                                | :heavy_check_mark:                                                                                                                                                   | Web Box ID.                                                                                                                                                          |
| `metadata`                                                                                                                                                           | Dict[str, *str*]                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Replacement customer metadata, or null to clear it. A string to string map: up to 50 keys, keys up to 40 characters, values up to 500 characters, and 16 KiB in all. |
| `name`                                                                                                                                                               | *Optional[str]*                                                                                                                                                      | :heavy_minus_sign:                                                                                                                                                   | New name.                                                                                                                                                            |
| `retries`                                                                                                                                                            | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                     | :heavy_minus_sign:                                                                                                                                                   | Configuration to override the default retry behavior of the client.                                                                                                  |

### Response

**[models.WebBox](../../models/webbox.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 408, 413, 415  | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## import_files

Stores files on a running Web Box's disk, outside its records, all or none. Import the files first, then records whose file fields name them by ref; an import of records that names a file the Web Box does not hold is refused at that record. A file whose content does not have its sha256 writes nothing and returns 400 validation with each problem by JSON pointer in records.issues. It returns 409 box_stopped or box_starting while the Web Box is not running, 409 box_rebuild_required when its Snapshot was built before the data model or its runtime cannot import files, 409 box_customer_hosted when it is served at an edge that cannot import files yet, 409 files_unavailable when the Web Box keeps no files, such as one started before its environment could keep them, 409 files_limit when the files are over the Web Box's limits, 409 clock_conflict while its clock is advancing, and 413 payload_too_large for a request over 16 MiB.

### Example Usage

<!-- UsageSnippet language="python" operationID="import-web-box-files" method="post" path="/v1/web-boxes/{id}/files" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.import_files(id="<id>", files=[
        {
            "content": "<value>",
            "sha256": "<value>",
        },
    ])

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                | Type                                                                                                                                                                                                                                                     | Required                                                                                                                                                                                                                                                 | Description                                                                                                                                                                                                                                              |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                                                                     | *str*                                                                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                                                       | Box ID.                                                                                                                                                                                                                                                  |
| `files`                                                                                                                                                                                                                                                  | List[[models.ImportFile](../../models/importfile.md)]                                                                                                                                                                                                    | :heavy_check_mark:                                                                                                                                                                                                                                       | The files to store, each with the SHA-256 of its bytes.                                                                                                                                                                                                  |
| `idempotency_key`                                                                                                                                                                                                                                        | *Optional[str]*                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                       | Optional key for retrying this import safely. A retry with the same key and request returns what the first import wrote without importing again, and waits for it while it runs. The same key with a different request returns 409 idempotency_conflict. |
| `retries`                                                                                                                                                                                                                                                | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                         | :heavy_minus_sign:                                                                                                                                                                                                                                       | Configuration to override the default retry behavior of the client.                                                                                                                                                                                      |

### Response

**[models.BoxFilesImport](../../models/boxfilesimport.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 409, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## list_records

Lists the records of one entity of a running Web Box's model, in key order. Each record has the entity's fields. It returns 409 box_stopped or box_starting while the Web Box is not running, and 409 box_rebuild_required when its Snapshot was built before the data model.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-web-box-records" method="get" path="/v1/web-boxes/{id}/records" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.list_records(id="<id>", entity="<value>", limit=50)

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

**[models.ListWebBoxRecordsResponse](../../models/listwebboxrecordsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 409            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## import_records

Imports records into a running Web Box's model, as one step labeled Import records. Every record is checked against its Snapshot's model first: its fields and their types and allowed values, its key, and each relation, which names a record of the import or of the Web Box. A refused record writes nothing and returns 400 validation with each problem by JSON pointer in records.issues. An entity whose model marks it injectable false cannot be imported. With actor, the Web Box acts as that record from this step on, and an actor that names no record, or one no actor can be, is refused at /actor. It returns 409 box_stopped or box_starting while the Web Box is not running, 409 box_rebuild_required when its Snapshot was built before the data model or its runtime cannot import or cannot take actor, 409 box_customer_hosted when it is served at an edge that cannot import yet, such as one in its workspace's own cloud, 409 clock_conflict while its clock is advancing, and 413 payload_too_large for an import over 16 MiB while the Web Box is served at its environment's edge.

### Example Usage

<!-- UsageSnippet language="python" operationID="import-web-box-records" method="post" path="/v1/web-boxes/{id}/records" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.import_records(id="<id>", entities={
        "key": [
            {
                "key": "<value>",
            },
            {
                "key": "<value>",
            },
            {
                "key": "<value>",
                "key1": "<value>",
                "key2": "<value>",
            },
        ],
        "key1": [
            {
                "key": "<value>",
            },
            {

            },
            {
                "key": "<value>",
                "key1": "<value>",
            },
        ],
        "key2": [],
    })

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                                                              | Type                                                                                                                                                                                                                                                                                                                                                                                   | Required                                                                                                                                                                                                                                                                                                                                                                               | Description                                                                                                                                                                                                                                                                                                                                                                            |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `id`                                                                                                                                                                                                                                                                                                                                                                                   | *str*                                                                                                                                                                                                                                                                                                                                                                                  | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                     | Box ID.                                                                                                                                                                                                                                                                                                                                                                                |
| `entities`                                                                                                                                                                                                                                                                                                                                                                             | Dict[str, List[Dict[str, *Any*]]]                                                                                                                                                                                                                                                                                                                                                      | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                                                     | Each entity's records, by entity name, at most 1000 of each, in the form the entity's model gives and its records list.                                                                                                                                                                                                                                                                |
| `idempotency_key`                                                                                                                                                                                                                                                                                                                                                                      | *Optional[str]*                                                                                                                                                                                                                                                                                                                                                                        | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | Optional key for retrying this import safely. A retry with the same key and request returns what the first import wrote without importing again, and waits for it while it runs. The same key with a different request returns 409 idempotency_conflict.                                                                                                                               |
| `actor`                                                                                                                                                                                                                                                                                                                                                                                | [Optional[models.ImportRecordsActor]](../../models/importrecordsactor.md)                                                                                                                                                                                                                                                                                                              | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | N/A                                                                                                                                                                                                                                                                                                                                                                                    |
| `mode`                                                                                                                                                                                                                                                                                                                                                                                 | [Optional[models.Mode]](../../models/mode.md)                                                                                                                                                                                                                                                                                                                                          | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | merge, the default, writes each record in place of the record of its key and keeps the others; replace first removes each record of an entity the import names whose key no record of the import holds, then writes the records as merge does. An import that would remove the record of the Box's default actor is refused, unless it includes that record or names another in actor. |
| `time`                                                                                                                                                                                                                                                                                                                                                                                 | [Optional[models.ImportRecordsTime]](../../models/importrecordstime.md)                                                                                                                                                                                                                                                                                                                | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | N/A                                                                                                                                                                                                                                                                                                                                                                                    |
| `retries`                                                                                                                                                                                                                                                                                                                                                                              | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                                                       | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                                                     | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                                                                    |

### Response

**[models.BoxRecordsImport](../../models/boxrecordsimport.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 409, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## list_record_counts

Lists how many records of each entity of its model a running Web Box holds, in its model's order. Its Snapshot's model gives the entities' fields and relations. It returns 409 box_stopped or box_starting while the Web Box is not running, and 409 box_rebuild_required when its Snapshot was built before the data model.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-web-box-record-counts" method="get" path="/v1/web-boxes/{id}/records/counts" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.list_record_counts(id="<id>", limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Box ID.                                                             |
| `cursor`                                                            | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Opaque next_cursor value from a previous page.                      |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size. Values below 1 use 50. Values above 200 use 200.         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListWebBoxRecordCountsResponse](../../models/listwebboxrecordcountsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 409            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## save

Saves a running Web Box, and its state when the save starts, as a Web Box Snapshot, and returns the Snapshot once it is ready. The Web Box keeps running and serving while its state freezes, and a paused one is woken. A Web Box in front of an API Box saves both, both ready or neither: the Snapshot's api_box_snapshot_id names the API Box Snapshot of the API Box's state, and that API Box must be running. A save that fails returns 500 save_failed, and one whose state is over the 1 GiB state limit 413 state_too_large; to save again, send a new Idempotency-Key, because the same key keeps returning that failure. A starting Web Box returns 409 box_starting, and a stopping or stopped one 409 box_stopped. While another save freezes its state, it returns 409 save_in_progress. A save still running after about 60 seconds returns 409 save_in_progress and keeps running; send the request again with the same Idempotency-Key to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="save-web-box" method="post" path="/v1/web-boxes/{id}/snapshot" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.save(id="<id>")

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

**[models.WebBoxSnapshot](../../models/webboxsnapshot.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 409, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |

## start

Starts a stopped Web Box from the state its stop saved, and returns it running, with its connection. A running or starting Web Box is returned once it runs and its API Box is not starting. A Web Box in front of an API Box also starts that API Box when it is stopped, and the response waits until both run; one whose API Box is stopped after it failed to start returns 500 box_start_failed. A stopping Web Box, or one whose API Box is stopping, returns 409 box_stopping. A Web Box, or an API Box it started, that fails to start returns 500 box_start_failed and is stopped again. One that is still starting after about 60 seconds, or whose API Box is, returns 409 box_starting; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="start-web-box" method="post" path="/v1/web-boxes/{id}/start" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.start(id="<id>")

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

Lists the Web Box's steps in order. Each request that changed state is one step; a request that only reads registers none. It returns 409 box_stopped or box_starting while the Web Box is not running.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-web-box-steps" method="get" path="/v1/web-boxes/{id}/steps" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.list_steps(id="<id>", limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Box ID.                                                             |
| `cursor`                                                            | *Optional[str]*                                                     | :heavy_minus_sign:                                                  | Opaque next_cursor value from a previous page.                      |
| `limit`                                                             | *Optional[int]*                                                     | :heavy_minus_sign:                                                  | Page size. Values below 1 use 50. Values above 200 use 200.         |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.ListWebBoxStepsResponse](../../models/listwebboxstepsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401, 404, 409            | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## stop

Stops a running Web Box and returns it stopped, with its connection: its state is saved and its runtime released. A stopped or stopping Web Box is returned once it is stopped. A Web Box in front of an API Box also stops that API Box, which saves the state, unless another Web Box or MCP Box in front of it is starting or running; the response then waits until the API Box is stopped. A starting Web Box returns 409 box_starting. One that is still stopping after about 60 seconds, or whose API Box is, returns 409 box_stopping; send the request again to wait for it.

### Example Usage

<!-- UsageSnippet language="python" operationID="stop-web-box" method="post" path="/v1/web-boxes/{id}/stop" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.web_boxes.stop(id="<id>")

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