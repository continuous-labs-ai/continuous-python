# Phase

What the build is doing, for display only, or null. The values can change.

## Example Usage

```python
from continuous.models import Phase

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Phase = "research"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"research"`
- `"build"`
- `"review"`
- `"qa"`
- `"repair"`
