# ListCloudboxesStatus

Optional status filter.

## Example Usage

```python
from continuous.models import ListCloudboxesStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListCloudboxesStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
