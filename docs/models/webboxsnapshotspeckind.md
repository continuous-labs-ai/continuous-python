# WebBoxSnapshotSpecKind

The specification of the API Box Snapshot it was built on, or recorded for one built on none. Null when it records none.

## Example Usage

```python
from continuous.models import WebBoxSnapshotSpecKind

# Open enum: unrecognized values are captured as UnrecognizedStr
value: WebBoxSnapshotSpecKind = "openapi"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"openapi"`
- `"wsdl"`
- `"graphql"`
- `"recorded"`
