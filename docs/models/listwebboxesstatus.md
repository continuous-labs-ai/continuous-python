# ListWebBoxesStatus

Only Web Boxes with this status.

## Example Usage

```python
from continuous.models import ListWebBoxesStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListWebBoxesStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
