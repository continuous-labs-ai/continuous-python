# continuous-labs

Python SDK for the Continuous API.

Speakeasy generates this SDK from the public Continuous API contract. The [API reference](https://docs.continuouslabs.ai/api-reference/overview) documents every operation. Report SDK and API problems in this repository.

<!-- Start Summary [summary] -->
## Summary

Continuous API: Start API Boxes, Web Boxes, MCP Boxes and Cloud Boxes from Snapshots. Authenticate with an API key sent as a Bearer token; only the operations that connect an agent need none.
<!-- End Summary [summary] -->

<!-- Start Table of Contents [toc] -->
## Table of Contents
<!-- $toc-max-depth=2 -->
* [continuous-labs](https://github.com/continuous-labs-ai/continuous-python/blob/master/#continuous-labs)
  * [SDK Installation](https://github.com/continuous-labs-ai/continuous-python/blob/master/#sdk-installation)
  * [IDE Support](https://github.com/continuous-labs-ai/continuous-python/blob/master/#ide-support)
  * [SDK Example Usage](https://github.com/continuous-labs-ai/continuous-python/blob/master/#sdk-example-usage)
  * [Authentication](https://github.com/continuous-labs-ai/continuous-python/blob/master/#authentication)
  * [Available Resources and Operations](https://github.com/continuous-labs-ai/continuous-python/blob/master/#available-resources-and-operations)
  * [Pagination](https://github.com/continuous-labs-ai/continuous-python/blob/master/#pagination)
  * [File uploads](https://github.com/continuous-labs-ai/continuous-python/blob/master/#file-uploads)
  * [Retries](https://github.com/continuous-labs-ai/continuous-python/blob/master/#retries)
  * [Error Handling](https://github.com/continuous-labs-ai/continuous-python/blob/master/#error-handling)
  * [Server Selection](https://github.com/continuous-labs-ai/continuous-python/blob/master/#server-selection)
  * [Custom HTTP Client](https://github.com/continuous-labs-ai/continuous-python/blob/master/#custom-http-client)
  * [Resource Management](https://github.com/continuous-labs-ai/continuous-python/blob/master/#resource-management)
  * [Debugging](https://github.com/continuous-labs-ai/continuous-python/blob/master/#debugging)
* [Development](https://github.com/continuous-labs-ai/continuous-python/blob/master/#development)
  * [Maturity](https://github.com/continuous-labs-ai/continuous-python/blob/master/#maturity)
  * [Contributions](https://github.com/continuous-labs-ai/continuous-python/blob/master/#contributions)

<!-- End Table of Contents [toc] -->

<!-- Start SDK Installation [installation] -->
## SDK Installation

> [!NOTE]
> **Python version upgrade policy**
>
> Once a Python version reaches its [official end of life date](https://devguide.python.org/versions/), a 3-month grace period is provided for users to upgrade. Following this grace period, the minimum python version supported in the SDK will be updated.

The SDK can be installed with *uv*, *pip*, or *poetry* package managers.

### uv

*uv* is a fast Python package installer and resolver, designed as a drop-in replacement for pip and pip-tools. It's recommended for its speed and modern Python tooling capabilities.

```bash
uv add continuous-labs
```

### PIP

*PIP* is the default package installer for Python, enabling easy installation and management of packages from PyPI via the command line.

```bash
pip install continuous-labs
```

### Poetry

*Poetry* is a modern tool that simplifies dependency management and package publishing by using a single `pyproject.toml` file to handle project metadata and dependencies.

```bash
poetry add continuous-labs
```

### Shell and script usage with `uv`

You can use this SDK in a Python shell with [uv](https://docs.astral.sh/uv/) and the `uvx` command that comes with it like so:

```shell
uvx --from continuous-labs python
```

It's also possible to write a standalone Python script without needing to set up a whole project like so:

```python
#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "continuous-labs",
# ]
# ///

from continuous import Continuous

sdk = Continuous(
  # SDK arguments
)

# Rest of script here...
```

Once that is saved to a file, you can run it with `uv run script.py` where
`script.py` can be replaced with the actual file name.
<!-- End SDK Installation [installation] -->

<!-- Start IDE Support [idesupport] -->
## IDE Support

### PyCharm

Generally, the SDK will work well with most IDEs out of the box. However, when using PyCharm, you can enjoy much better integration with Pydantic by installing an additional plugin.

- [PyCharm Pydantic Plugin](https://docs.pydantic.dev/latest/integrations/pycharm/)
<!-- End IDE Support [idesupport] -->

<!-- Start SDK Example Usage [usage] -->
## SDK Example Usage

### Example

```python
# Synchronous Example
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

</br>

The same SDK client can also be used to make asynchronous requests by importing asyncio.

```python
# Asynchronous Example
import asyncio
from continuous import Continuous
import os

async def main():

    async with Continuous(
        api_key=os.getenv("CONTINUOUS_API_KEY", ""),
    ) as c_client:

        res = await c_client.api_box_builds.list_async(limit=50)

        while res is not None:
            # Handle items

            res = res.next()

asyncio.run(main())
```
<!-- End SDK Example Usage [usage] -->

<!-- Start Authentication [security] -->
## Authentication

### Per-Client Security Schemes

This SDK supports the following security scheme globally:

| Name      | Type | Scheme      | Environment Variable |
| --------- | ---- | ----------- | -------------------- |
| `api_key` | http | HTTP Bearer | `CONTINUOUS_API_KEY` |

To authenticate with the API the `api_key` parameter must be set when initializing the SDK client instance. For example:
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
<!-- End Authentication [security] -->

<!-- Start Available Resources and Operations [operations] -->
## Available Resources and Operations

<details open>
<summary>Available methods</summary>

### [ApiBoxBuilds](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#list) - List API Box builds
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#create) - Create API Box build
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#delete) - Delete API Box build
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#get) - Get API Box build
* [cancel](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#cancel) - Cancel API Box build
* [pause](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#pause) - Pause API Box build
* [resume](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxbuilds/README.md#resume) - Resume API Box build

### [ApiBoxSnapshots](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#list) - List API Box Snapshots
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#delete) - Delete API Box Snapshot
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#get) - Get API Box Snapshot
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#update) - Update API Box Snapshot
* [clone](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#clone) - Clone API Box Snapshot
* [get_model](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxsnapshots/README.md#get_model) - Get API Box Snapshot model

### [ApiBoxes](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#list) - List API Boxes
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#create) - Create API Box
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#delete) - Delete API Box
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#get) - Get API Box
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#update) - Update API Box
* [import_files](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#import_files) - Import API Box files
* [list_records](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#list_records) - List API Box records
* [import_records](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#import_records) - Import API Box records
* [list_record_counts](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#list_record_counts) - List API Box record counts
* [save](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#save) - Save API Box as Snapshot
* [start](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#start) - Start API Box
* [list_steps](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#list_steps) - List API Box steps
* [stop](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/apiboxes/README.md#stop) - Stop API Box

### [CloudBoxSnapshots](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxsnapshots/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxsnapshots/README.md#list) - List Cloud Box Snapshots
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxsnapshots/README.md#delete) - Delete Cloud Box Snapshot
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxsnapshots/README.md#get) - Get Cloud Box Snapshot
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxsnapshots/README.md#update) - Update Cloud Box Snapshot

### [CloudBoxes](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#list) - List Cloud Boxes
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#create) - Create Cloud Box
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#delete) - Delete Cloud Box
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#get) - Get Cloud Box
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#update) - Update Cloud Box
* [list_public_addresses](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#list_public_addresses) - List Cloud Box public addresses
* [save](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#save) - Save Cloud Box as Snapshot
* [start](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#start) - Start Cloud Box
* [stop](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/cloudboxes/README.md#stop) - Stop Cloud Box

### [Connect](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/connect/README.md)

* [start](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/connect/README.md#start) - Start connecting an agent
* [create_token](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/connect/README.md#create_token) - Get the agent's API key

### [Credentials](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md#list) - List credentials
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md#create) - Create credential
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md#delete) - Delete credential
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md#get) - Get credential
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/credentials/README.md#update) - Update credential

### [McpBoxBuilds](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#list) - List MCP Box builds
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#create) - Create MCP Box build
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#delete) - Delete MCP Box build
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#get) - Get MCP Box build
* [cancel](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#cancel) - Cancel MCP Box build
* [pause](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#pause) - Pause MCP Box build
* [resume](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxbuilds/README.md#resume) - Resume MCP Box build

### [McpBoxSnapshots](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md#list) - List MCP Box Snapshots
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md#delete) - Delete MCP Box Snapshot
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md#get) - Get MCP Box Snapshot
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md#update) - Update MCP Box Snapshot
* [clone](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxsnapshots/README.md#clone) - Clone MCP Box Snapshot

### [McpBoxes](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#list) - List MCP Boxes
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#create) - Create MCP Box
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#delete) - Delete MCP Box
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#get) - Get MCP Box
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#update) - Update MCP Box
* [save](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#save) - Save MCP Box as Snapshot
* [start](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#start) - Start MCP Box
* [stop](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/mcpboxes/README.md#stop) - Stop MCP Box

### [WebBoxBuilds](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#list) - List Web Box builds
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#create) - Create Web Box build
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#delete) - Delete Web Box build
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#get) - Get Web Box build
* [cancel](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#cancel) - Cancel Web Box build
* [pause](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#pause) - Pause Web Box build
* [resume](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxbuilds/README.md#resume) - Resume Web Box build

### [WebBoxSnapshots](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#list) - List Web Box Snapshots
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#delete) - Delete Web Box Snapshot
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#get) - Get Web Box Snapshot
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#update) - Update Web Box Snapshot
* [clone](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#clone) - Clone Web Box Snapshot
* [get_model](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxsnapshots/README.md#get_model) - Get Web Box Snapshot model

### [WebBoxes](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md)

* [list](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#list) - List Web Boxes
* [create](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#create) - Create Web Box
* [delete](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#delete) - Delete Web Box
* [get](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#get) - Get Web Box
* [update](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#update) - Update Web Box
* [import_files](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#import_files) - Import Web Box files
* [list_records](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#list_records) - List Web Box records
* [import_records](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#import_records) - Import Web Box records
* [list_record_counts](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#list_record_counts) - List Web Box record counts
* [save](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#save) - Save Web Box as Snapshot
* [start](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#start) - Start Web Box
* [list_steps](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#list_steps) - List Web Box steps
* [stop](https://github.com/continuous-labs-ai/continuous-python/blob/master/docs/sdks/webboxes/README.md#stop) - Stop Web Box

</details>
<!-- End Available Resources and Operations [operations] -->

<!-- Start Pagination [pagination] -->
## Pagination

Some of the endpoints in this SDK support pagination. To use pagination, you make your SDK calls as usual, but the
returned response object will have a `Next` method that can be called to pull down the next group of results. If the
return value of `Next` is `None`, then there are no more pages to be fetched.

Here's an example of one such pagination call:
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
<!-- End Pagination [pagination] -->

<!-- Start File uploads [file-upload] -->
## File uploads

Certain SDK methods accept file objects as part of a request body or multi-part request. It is possible and typically recommended to upload files as a stream rather than reading the entire contents into memory. This avoids excessive memory consumption and potentially crashing with out-of-memory errors when working with very large files. The following example demonstrates how to attach a file stream to a request.

> [!TIP]
>
> For endpoints that handle file uploads bytes arrays can also be used. However, using streams is recommended for large files.
>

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
<!-- End File uploads [file-upload] -->

<!-- Start Retries [retries] -->
## Retries

Some of the endpoints in this SDK support retries. If you use the SDK without any configuration, it will fall back to the default retry strategy provided by the API. However, the default retry strategy can be overridden on a per-operation basis, or across the entire SDK.

To change the default retry strategy for a single API call, simply provide a `RetryConfig` object to the call:
```python
from continuous import Continuous
from continuous.utils import BackoffStrategy, RetryConfig
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.list(limit=50,
        RetryConfig("backoff", BackoffStrategy(1, 50, 1.1, 100), False))

    while res is not None:
        # Handle items

        res = res.next()

```

If you'd like to override the default retry strategy for all operations that support retries, you can use the `retry_config` optional parameter when initializing the SDK:
```python
from continuous import Continuous
from continuous.utils import BackoffStrategy, RetryConfig
import os


with Continuous(
    retry_config=RetryConfig("backoff", BackoffStrategy(1, 50, 1.1, 100), False),
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```
<!-- End Retries [retries] -->

<!-- Start Error Handling [errors] -->
## Error Handling

[`ContinuousError`](https://github.com/continuous-labs-ai/continuous-python/blob/master/./src/continuous/errors/continuouserror.py) is the base class for all HTTP error responses. It has the following properties:

| Property           | Type             | Description                                                                             |
| ------------------ | ---------------- | --------------------------------------------------------------------------------------- |
| `err.message`      | `str`            | Error message                                                                           |
| `err.status_code`  | `int`            | HTTP response status code eg `404`                                                      |
| `err.headers`      | `httpx.Headers`  | HTTP response headers                                                                   |
| `err.body`         | `str`            | HTTP body. Can be empty string if no body is returned.                                  |
| `err.raw_response` | `httpx.Response` | Raw HTTP response                                                                       |
| `err.data`         |                  | Optional. Some errors may contain structured data. [See Error Classes](https://github.com/continuous-labs-ai/continuous-python/blob/master/#error-classes). |

### Example
```python
from continuous import Continuous, errors
import os


with Continuous(
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:
    res = None
    try:

        res = c_client.api_box_builds.list(limit=50)

        while res is not None:
            # Handle items

            res = res.next()


    except errors.ContinuousError as e:
        # The base class for HTTP error responses
        print(e.message)
        print(e.status_code)
        print(e.body)
        print(e.headers)
        print(e.raw_response)

        # Depending on the method different errors may be thrown
        if isinstance(e, errors.APIError):
            print(e.data.code)  # str
            print(e.data.detail)  # str
            print(e.data.records)  # OptionalNullable[models.RecordsRefusal]
            print(e.data.validation)  # OptionalNullable[models.SpecificationValidation]
```

### Error Classes
**Primary errors:**
* [`ContinuousError`](https://github.com/continuous-labs-ai/continuous-python/blob/master/./src/continuous/errors/continuouserror.py): The base class for HTTP error responses.
  * [`APIError`](https://github.com/continuous-labs-ai/continuous-python/blob/master/./src/continuous/errors/apierror.py): Bad Request.

<details><summary>Less common errors (5)</summary>

<br />

**Network errors:**
* [`httpx.RequestError`](https://www.python-httpx.org/exceptions/#httpx.RequestError): Base class for request errors.
    * [`httpx.ConnectError`](https://www.python-httpx.org/exceptions/#httpx.ConnectError): HTTP client was unable to make a request to a server.
    * [`httpx.TimeoutException`](https://www.python-httpx.org/exceptions/#httpx.TimeoutException): HTTP request timed out.


**Inherit from [`ContinuousError`](https://github.com/continuous-labs-ai/continuous-python/blob/master/./src/continuous/errors/continuouserror.py)**:
* [`ResponseValidationError`](https://github.com/continuous-labs-ai/continuous-python/blob/master/./src/continuous/errors/responsevalidationerror.py): Type mismatch between the response data and the expected Pydantic model. Provides access to the Pydantic validation error via the `cause` attribute.

</details>
<!-- End Error Handling [errors] -->

<!-- Start Server Selection [server] -->
## Server Selection

### Override Server URL Per-Client

The default server can be overridden globally by passing a URL to the `server_url: str` optional parameter when initializing the SDK client instance. For example:
```python
from continuous import Continuous
import os


with Continuous(
    server_url="https://api.continuouslabs.ai",
    api_key=os.getenv("CONTINUOUS_API_KEY", ""),
) as c_client:

    res = c_client.api_box_builds.list(limit=50)

    while res is not None:
        # Handle items

        res = res.next()

```
<!-- End Server Selection [server] -->

<!-- Start Custom HTTP Client [http-client] -->
## Custom HTTP Client

The Python SDK makes API calls using the [httpx](https://www.python-httpx.org/) HTTP library.  In order to provide a convenient way to configure timeouts, cookies, proxies, custom headers, and other low-level configuration, you can initialize the SDK client with your own HTTP client instance.
Depending on whether you are using the sync or async version of the SDK, you can pass an instance of `HttpClient` or `AsyncHttpClient` respectively, which are Protocol's ensuring that the client has the necessary methods to make API calls.
This allows you to wrap the client with your own custom logic, such as adding custom headers, logging, or error handling, or you can just pass an instance of `httpx.Client` or `httpx.AsyncClient` directly.

For example, you could specify a header for every request that this sdk makes as follows:
```python
from continuous import Continuous
import httpx

http_client = httpx.Client(headers={"x-custom-header": "someValue"})
s = Continuous(client=http_client)
```

or you could wrap the client with your own custom logic:
```python
from continuous import Continuous
from continuous.httpclient import AsyncHttpClient
import httpx

class CustomClient(AsyncHttpClient):
    client: AsyncHttpClient

    def __init__(self, client: AsyncHttpClient):
        self.client = client

    async def send(
        self,
        request: httpx.Request,
        *,
        stream: bool = False,
        auth: Union[
            httpx._types.AuthTypes, httpx._client.UseClientDefault, None
        ] = httpx.USE_CLIENT_DEFAULT,
        follow_redirects: Union[
            bool, httpx._client.UseClientDefault
        ] = httpx.USE_CLIENT_DEFAULT,
    ) -> httpx.Response:
        request.headers["Client-Level-Header"] = "added by client"

        return await self.client.send(
            request, stream=stream, auth=auth, follow_redirects=follow_redirects
        )

    def build_request(
        self,
        method: str,
        url: httpx._types.URLTypes,
        *,
        content: Optional[httpx._types.RequestContent] = None,
        data: Optional[httpx._types.RequestData] = None,
        files: Optional[httpx._types.RequestFiles] = None,
        json: Optional[Any] = None,
        params: Optional[httpx._types.QueryParamTypes] = None,
        headers: Optional[httpx._types.HeaderTypes] = None,
        cookies: Optional[httpx._types.CookieTypes] = None,
        timeout: Union[
            httpx._types.TimeoutTypes, httpx._client.UseClientDefault
        ] = httpx.USE_CLIENT_DEFAULT,
        extensions: Optional[httpx._types.RequestExtensions] = None,
    ) -> httpx.Request:
        return self.client.build_request(
            method,
            url,
            content=content,
            data=data,
            files=files,
            json=json,
            params=params,
            headers=headers,
            cookies=cookies,
            timeout=timeout,
            extensions=extensions,
        )

s = Continuous(async_client=CustomClient(httpx.AsyncClient()))
```
### httpx2 (Pydantic's httpx fork)

[httpx2](https://httpx2.pydantic.dev/) is Pydantic's maintained fork of `httpx`. To run this SDK on httpx2, call `alias_httpx()` at your program's entry point, before importing the SDK, so every `import httpx` — including the ones inside the SDK — resolves to `httpx2`:
```python
import httpx2

httpx2.alias_httpx()

from continuous import Continuous

s = Continuous()
```

An SDK can also be generated against httpx2 directly, so it depends on the fork instead of `httpx`, by setting `python.httpClientLibrary: httpx2` in `gen.yaml`.
<!-- End Custom HTTP Client [http-client] -->

<!-- Start Resource Management [resource-management] -->
## Resource Management

The `Continuous` class implements the context manager protocol and registers a finalizer function to close the underlying sync and async HTTPX clients it uses under the hood. This will close HTTP connections, release memory and free up other resources held by the SDK. In short-lived Python programs and notebooks that make a few SDK method calls, resource management may not be a concern. However, in longer-lived programs, it is beneficial to create a single SDK instance via a [context manager][context-manager] and reuse it across the application.

[context-manager]: https://docs.python.org/3/reference/datamodel.html#context-managers

```python
from continuous import Continuous
import os
def main():

    with Continuous(
        api_key=os.getenv("CONTINUOUS_API_KEY", ""),
    ) as c_client:
        # Rest of application here...


# Or when using async:
async def amain():

    async with Continuous(
        api_key=os.getenv("CONTINUOUS_API_KEY", ""),
    ) as c_client:
        # Rest of application here...
```
<!-- End Resource Management [resource-management] -->

<!-- Start Debugging [debug] -->
## Debugging

You can setup your SDK to emit debug logs for SDK requests and responses.

You can pass your own logger class directly into your SDK.
```python
from continuous import Continuous
import logging

logging.basicConfig(level=logging.DEBUG)
s = Continuous(debug_logger=logging.getLogger("continuous"))
```

You can also enable a default debug logger by setting an environment variable `CONTINUOUS_DEBUG` to true.
<!-- End Debugging [debug] -->

<!-- Placeholder for Future Speakeasy SDK Sections -->

# Development

## Maturity

This SDK is in beta, and there may be breaking changes between versions without a major version update. Therefore, we recommend pinning usage
to a specific package version. This way, you can install the same version each time without breaking changes unless you are intentionally
looking for the latest version.

## Contributions

While we value open-source contributions to this SDK, this library is generated programmatically. Any manual changes added to internal files will be overwritten on the next generation. 
We look forward to hearing your feedback. Feel free to open a PR or an issue with a proof of concept and we'll do our best to include it in a future release. 

### SDK Created by [Speakeasy](https://www.speakeasy.com/?utm_source=continuous-api&utm_campaign=python)
