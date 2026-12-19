# BoxBuildSpecKind

The specification the build reads, or null until it has read one: recorded for a Web Box build on no API Box Snapshot.

## Example Usage

```python
from continuous.models import BoxBuildSpecKind

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BoxBuildSpecKind = "openapi"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"openapi"`
- `"wsdl"`
- `"graphql"`
- `"recorded"`
