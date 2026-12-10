# CloudBoxSnapshotSource

catalog for a Snapshot Continuous publishes, box for one saved from a Cloud Box.

## Example Usage

```python
from continuous.models import CloudBoxSnapshotSource

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxSnapshotSource = "catalog"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"catalog"`
- `"box"`
