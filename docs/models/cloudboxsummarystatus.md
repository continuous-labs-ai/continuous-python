# CloudBoxSummaryStatus

starting while its runtime boots; running while it serves requests; stopping while it saves its state; stopped when it holds no runtime; deleted in a list of deleted Cloud Boxes. A start restores the saved state.

## Example Usage

```python
from continuous.models import CloudBoxSummaryStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: CloudBoxSummaryStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
- `"deleted"`
