# CloudBoxErrorCode

Stable Cloud Box error code: cloudbox_start_failed when it did not start, cloudbox_runtime_lost when it was lost while it ran, with its state, and box_quota_exceeded when the Workspace reached its active Cloud Box limit while it started.

## Example Usage

```python
from continuous.models import CloudBoxErrorCode

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxErrorCode = "cloudbox_start_failed"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"cloudbox_start_failed"`
- `"cloudbox_runtime_lost"`
- `"box_quota_exceeded"`
