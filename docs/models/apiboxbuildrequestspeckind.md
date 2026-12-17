# APIBoxBuildRequestSpecKind

Source specification format. Omission detects the format; GraphQL SDL needs graphql, and a GraphQL introspection result is stored as SDL.

## Example Usage

```python
from continuous.models import APIBoxBuildRequestSpecKind

# Open enum: unrecognized values are captured as UnrecognizedStr
value: APIBoxBuildRequestSpecKind = "openapi"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"openapi"`
- `"wsdl"`
- `"graphql"`
