# CloudBoxSnapshotStatus

creating while a save runs. A Cloud Box can start from a ready Snapshot. unavailable is a catalog Snapshot a newer revision replaced.

## Example Usage

```python
from continuous.models import CloudBoxSnapshotStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxSnapshotStatus = "creating"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"creating"`
- `"ready"`
- `"failed"`
- `"unavailable"`
