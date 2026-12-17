# ListMcpBoxBuildsStatus

Only builds with this status.

## Example Usage

```python
from continuous.models import ListMcpBoxBuildsStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListMcpBoxBuildsStatus = "pending"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"pending"`
- `"running"`
- `"waiting"`
- `"succeeded"`
- `"failed"`
- `"canceled"`
