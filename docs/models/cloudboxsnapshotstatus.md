# CloudBoxSnapshotStatus

ready: Cloud Boxes can start from it. unavailable: a newer revision replaced this catalog Snapshot; Cloud Boxes started from it still name it in snapshot_id, but new ones cannot start from it. coming_soon: a catalog Snapshot of a cloud that is not available yet; no Cloud Box can start from it. Lists return ready Snapshots unless status asks for coming_soon.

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
- `"coming_soon"`
