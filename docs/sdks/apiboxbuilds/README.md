# ApiBoxBuilds

## Overview

Build API Box Snapshots from an OpenAPI, WSDL or GraphQL document. Pause, resume and cancel builds.

### Available Operations

* [list](#list) - List API Box builds
* [create](#create) - Create API Box build
* [delete](#delete) - Delete API Box build
* [get](#get) - Get API Box build
* [cancel](#cancel) - Cancel API Box build
* [pause](#pause) - Pause API Box build
* [resume](#resume) - Resume API Box build

## list

Returns the workspace's API Box builds, newest first. Results can be filtered by status and by the Snapshot a build started from.

### Example Usage

<!-- UsageSnippet language="python" operationID="list-api-box-builds" method="get" path="/v1/api-box-builds" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```

### Parameters

| Parameter                                                                         | Type                                                                              | Required                                                                          | Description                                                                       |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `status`                                                                          | [Optional[models.ListAPIBoxBuildsStatus]](../../models/listapiboxbuildsstatus.md) | :heavy_minus_sign:                                                                | Only builds with this status.                                                     |
| `parent_snapshot_id`                                                              | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | Only builds that started from this Snapshot.                                      |
| `limit`                                                                           | *Optional[int]*                                                                   | :heavy_minus_sign:                                                                | Page size. Values below 1 use 50. Values above 200 use 200.                       |
| `cursor`                                                                          | *Optional[str]*                                                                   | :heavy_minus_sign:                                                                | Opaque next_cursor value from a previous page.                                    |
| `retries`                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                  | :heavy_minus_sign:                                                                | Configuration to override the default retry behavior of the client.               |

### Response

**[models.ListAPIBoxBuildsResponse](../../models/listapiboxbuildsresponse.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 400, 401                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## create

Starts a build and returns it; a request repeated with its Idempotency-Key returns the same build. Get the build until its status is succeeded, failed or canceled; snapshot_id then names the Snapshot a succeeded build made. Send multipart/form-data with a JSON part named request, a file part named spec with the OpenAPI, WSDL or GraphQL document, and optional file parts named document with vendor documentation. To build on a Snapshot, set parent_snapshot_id; the spec part is then optional. The built service has no simulated clock: its scheduled work runs at the first request at or after its time. Builds of every kind share one queue and the daily quota.

### Example Usage

<!-- UsageSnippet language="python" operationID="create-api-box-build" method="post" path="/v1/api-box-builds" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.create(request={})

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                                                                         | Type                                                                                                                                                                                                                                                                                                                                              | Required                                                                                                                                                                                                                                                                                                                                          | Description                                                                                                                                                                                                                                                                                                                                       |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `request`                                                                                                                                                                                                                                                                                                                                         | [models.APIBoxBuildRequest](../../models/apiboxbuildrequest.md)                                                                                                                                                                                                                                                                                   | :heavy_check_mark:                                                                                                                                                                                                                                                                                                                                | N/A                                                                                                                                                                                                                                                                                                                                               |
| `idempotency_key`                                                                                                                                                                                                                                                                                                                                 | *Optional[str]*                                                                                                                                                                                                                                                                                                                                   | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                | Optional key for retrying this create safely. A retry with the same key and request returns the original result with its status; the same key with a different request returns 409 idempotency_conflict. Without a key, each request creates a new resource. The key is recorded before the build starts, so a retry never starts a second build. |
| `document`                                                                                                                                                                                                                                                                                                                                        | List[[models.CreateAPIBoxBuildDocument](../../models/createapiboxbuilddocument.md)]                                                                                                                                                                                                                                                               | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                | Vendor documentation the builder and reviewer read before they start, as repeated file parts: UTF-8 text (.md, .txt, .html, .json, .yaml, .xml, .csv) or PDF (.pdf). The documents share the request body limit with the spec.                                                                                                                    |
| `spec`                                                                                                                                                                                                                                                                                                                                            | [Optional[models.Spec]](../../models/spec.md)                                                                                                                                                                                                                                                                                                     | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                | OpenAPI, WSDL or GraphQL document, UTF-8 encoded, at most 64 MiB.                                                                                                                                                                                                                                                                                 |
| `retries`                                                                                                                                                                                                                                                                                                                                         | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                                                                                                                                                | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                                                                               |

### Response

**[models.BoxBuild](../../models/boxbuild.md)**

### Errors

| Error Type                             | Status Code                            | Content Type                           |
| -------------------------------------- | -------------------------------------- | -------------------------------------- |
| errors.APIError                        | 400, 401, 404, 408, 409, 413, 415, 429 | application/problem+json               |
| errors.APIError                        | 500, 503                               | application/problem+json               |
| errors.ContinuousDefaultError          | 4XX, 5XX                               | \*/\*                                  |

## delete

Deletes a build that did not succeed. One that has not ended is canceled, then deleted. A build that succeeded returns 409 build_succeeded: delete its Snapshot instead.

### Example Usage

<!-- UsageSnippet language="python" operationID="delete-api-box-build" method="delete" path="/v1/api-box-builds/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    c_client.api_box_builds.delete(id="<id>")

    # Use the SDK ...

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Build ID.                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## get

Returns a build. Poll it until its status is succeeded, failed or canceled; snapshot_id then names the Snapshot a succeeded build made.

### Example Usage

<!-- UsageSnippet language="python" operationID="get-api-box-build" method="get" path="/v1/api-box-builds/{id}" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.get(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Build ID.                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.BoxBuild](../../models/boxbuild.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404                      | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## cancel

Cancels a build and returns it once it is canceled. A canceled build is returned unchanged. A build that succeeded or failed, including one that ended before the cancel took effect, returns 409 build_ended.

### Example Usage

<!-- UsageSnippet language="python" operationID="cancel-api-box-build" method="post" path="/v1/api-box-builds/{id}/cancel" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.cancel(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Build ID.                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.BoxBuild](../../models/boxbuild.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## pause

Asks a build to pause and returns it at once. The build pauses once the tool it runs returns; poll it until its status is waiting, then resume it. A build that already waits is returned unchanged. A build that has ended returns 409 build_ended.

### Example Usage

<!-- UsageSnippet language="python" operationID="pause-api-box-build" method="post" path="/v1/api-box-builds/{id}/pause" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.pause(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                           | Type                                                                | Required                                                            | Description                                                         |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------- |
| `id`                                                                | *str*                                                               | :heavy_check_mark:                                                  | Build ID.                                                           |
| `retries`                                                           | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)    | :heavy_minus_sign:                                                  | Configuration to override the default retry behavior of the client. |

### Response

**[models.BoxBuild](../../models/boxbuild.md)**

### Errors

| Error Type                    | Status Code                   | Content Type                  |
| ----------------------------- | ----------------------------- | ----------------------------- |
| errors.APIError               | 401, 404, 409                 | application/problem+json      |
| errors.APIError               | 500, 503                      | application/problem+json      |
| errors.ContinuousDefaultError | 4XX, 5XX                      | \*/\*                         |

## resume

Ends a build's wait, or a pause it has not yet taken, and returns the build once it runs again. A build that waits for more time needs add_seconds. A build that runs is returned unchanged. A build that has ended returns 409 build_ended.

### Example Usage

<!-- UsageSnippet language="python" operationID="resume-api-box-build" method="post" path="/v1/api-box-builds/{id}/resume" -->
```python
from continuous import Continuous
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.resume(id="<id>")

    # Handle response
    print(res)

```

### Parameters

| Parameter                                                                                                                                                                                                                                                                                        | Type                                                                                                                                                                                                                                                                                             | Required                                                                                                                                                                                                                                                                                         | Description                                                                                                                                                                                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `id`                                                                                                                                                                                                                                                                                             | *str*                                                                                                                                                                                                                                                                                            | :heavy_check_mark:                                                                                                                                                                                                                                                                               | Build ID.                                                                                                                                                                                                                                                                                        |
| `add_seconds`                                                                                                                                                                                                                                                                                    | *Optional[int]*                                                                                                                                                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                                                                                               | Seconds to add to a build that waits for more time, from 1 to the largest timeout_seconds a build request accepts. Required for a build whose build.waiting.type is time_limit, and refused for any other wait. The build's time limit with every addition is at most 259200 seconds (72 hours). |
| `message`                                                                                                                                                                                                                                                                                        | *Optional[str]*                                                                                                                                                                                                                                                                                  | :heavy_minus_sign:                                                                                                                                                                                                                                                                               | A message for the build, such as what changed while it waited. The agent of the stage that resumes, such as the builder, research, review or QA, reads it once, at its next turn. At most 16,384 characters and 65,536 UTF-8 bytes; must not be blank or contain U+0000.                         |
| `retries`                                                                                                                                                                                                                                                                                        | [Optional[utils.RetryConfig]](../../models/utils/retryconfig.md)                                                                                                                                                                                                                                 | :heavy_minus_sign:                                                                                                                                                                                                                                                                               | Configuration to override the default retry behavior of the client.                                                                                                                                                                                                                              |

### Response

**[models.BoxBuild](../../models/boxbuild.md)**

### Errors

| Error Type                        | Status Code                       | Content Type                      |
| --------------------------------- | --------------------------------- | --------------------------------- |
| errors.APIError                   | 400, 401, 404, 408, 409, 413, 415 | application/problem+json          |
| errors.APIError                   | 500, 503                          | application/problem+json          |
| errors.ContinuousDefaultError     | 4XX, 5XX                          | \*/\*                             |