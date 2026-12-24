# CloudBoxSnapshotType

The cloud the Snapshot emulates. Cloud Boxes take their Snapshot's type.

## Example Usage

```python
from continuous.models import CloudBoxSnapshotType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxSnapshotType = "aws"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"aws"`
- `"gcp"`
- `"azure"`
