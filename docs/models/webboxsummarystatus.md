# WebBoxSummaryStatus

starting while its runtime boots; running while it serves its app; stopping while it saves its state; stopped when it holds no runtime; deleted in a list of deleted Web Boxes. A start resumes the saved state.

## Example Usage

```python
from continuous.models import WebBoxSummaryStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: WebBoxSummaryStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
- `"deleted"`
