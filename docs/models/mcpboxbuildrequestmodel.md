# MCPBoxBuildRequestModel

Model that builds and reviews the Snapshot. Omission means combined without parent_snapshot_id and the parent's model with it.

## Example Usage

```python
from continuous.models import MCPBoxBuildRequestModel

# Open enum: unrecognized values are captured as UnrecognizedStr
value: MCPBoxBuildRequestModel = "gpt-6.3-astra"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"gpt-6.3-astra"`
- `"gpt-6.2-sol"`
- `"claude-opus-5-5"`
- `"claude-opus-5-6"`
- `"claude-fable-5-2"`
- `"combined"`
