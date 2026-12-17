# ListMcpBoxesStatus

Only MCP Boxes with this status.

## Example Usage

```python
from continuous.models import ListMcpBoxesStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: ListMcpBoxesStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
