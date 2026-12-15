# BuildAPIBoxSnapshotRequestModel

Model that builds and reviews the Snapshot. Omission means combined without parent_id and the parent's model with it. Its provider is derived from the model. combined currently builds, reviews, and runs QA exactly as claude-opus-5-5 does.

## Example Usage

```python
from continuous.models import BuildAPIBoxSnapshotRequestModel

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BuildAPIBoxSnapshotRequestModel = "gpt-6.2-astra"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"gpt-6.2-astra"`
- `"gpt-6.2-sol"`
- `"claude-opus-5-5"`
- `"claude-fable-5-2"`
- `"combined"`
