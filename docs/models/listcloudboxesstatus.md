# ListCloudBoxesStatus

Only Cloud Boxes with this status.

## Example Usage

```python
from continuous.models import ListCloudBoxesStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListCloudBoxesStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
