<!-- Start SDK Example Usage [usage] -->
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