# ListAPIBoxesStatus

Only API Boxes with this status.

## Example Usage

```python
from continuous.models import ListAPIBoxesStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListAPIBoxesStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
