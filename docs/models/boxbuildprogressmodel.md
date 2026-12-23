# BoxBuildProgressModel

The model the builder and reviewer run on, or combined. The values can change.

## Example Usage

```python
from continuous.models import BoxBuildProgressModel

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BoxBuildProgressModel = "gpt-6.3-astra"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"gpt-6.3-astra"`
- `"gpt-6.2-sol"`
- `"claude-opus-5-5"`
- `"claude-opus-5-6"`
- `"claude-fable-5-2"`
- `"combined"`
