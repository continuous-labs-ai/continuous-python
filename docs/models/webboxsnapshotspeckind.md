# WebBoxSnapshotSpecKind

The specification the Snapshot was built from: that of the API Box Snapshot it was built on, or recorded for one built on none, whose spec names the app's origin. Null until the build has read it.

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
