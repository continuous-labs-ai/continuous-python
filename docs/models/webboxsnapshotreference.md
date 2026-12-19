# WebBoxSnapshotReference

What the Snapshot was built from: live_app, the vendor's live web app through a login, or screenshots, those in its documents.

## Example Usage

```python
from continuous.models import WebBoxSnapshotReference

# Open enum: unrecognized values are captured as UnrecognizedStr
value: WebBoxSnapshotReference = "live_app"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"live_app"`
- `"screenshots"`
