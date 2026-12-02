# MCPBoxSnapshotSpecKind

The specification of the API Box Snapshot it was built against, or null until the build has read it.

## Example Usage

```python
from continuous.models import MCPBoxSnapshotSpecKind

# Open enum: unrecognized values are captured as UnrecognizedStr
value: MCPBoxSnapshotSpecKind = "openapi"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"openapi"`
- `"graphql"`
