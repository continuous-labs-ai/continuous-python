# BoxBuildStatus

pending until the build starts; running while it builds; waiting while it waits for the requester, as waiting describes; succeeded, failed and canceled are final.

## Example Usage

```python
from continuous.models import BoxBuildStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BoxBuildStatus = "pending"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"pending"`
- `"running"`
- `"waiting"`
- `"succeeded"`
- `"failed"`
- `"canceled"`
