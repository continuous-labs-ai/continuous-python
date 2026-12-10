# ListCloudboxSnapshotsStatus

Optional status filter.

## Example Usage

```python
from continuous.models import ListCloudboxSnapshotsStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListCloudboxSnapshotsStatus = "creating"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"creating"`
- `"ready"`
- `"failed"`
- `"unavailable"`
