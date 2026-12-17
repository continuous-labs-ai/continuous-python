# ListWebBoxBuildsStatus

Only builds with this status.

## Example Usage

```python
from continuous.models import ListWebBoxBuildsStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListWebBoxBuildsStatus = "pending"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"pending"`
- `"running"`
- `"waiting"`
- `"succeeded"`
- `"failed"`
- `"canceled"`
