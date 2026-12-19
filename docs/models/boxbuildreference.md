# BoxBuildReference

For a Web Box build, what it builds from; null otherwise.

## Example Usage

```python
from continuous.models import BoxBuildReference

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BoxBuildReference = "live_app"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"live_app"`
- `"screenshots"`
