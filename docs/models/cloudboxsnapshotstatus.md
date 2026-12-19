# CloudBoxSnapshotStatus

ready: Cloud Boxes can start from it. unavailable: a newer revision replaced this catalog Snapshot; Cloud Boxes started from it still name it in snapshot_id, but new ones cannot start from it. Lists return ready Snapshots only.

## Example Usage

```python
from continuous.models import CloudBoxSnapshotStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxSnapshotStatus = "ready"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"ready"`
- `"unavailable"`
