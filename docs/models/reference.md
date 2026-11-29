# Reference

What the Snapshot was built from: live_app, the vendor's live web app through a login, or screenshots, those in its documents, of an app with no website. Set by the routes and the events stream of one Snapshot; null in lists and workspace events.

## Example Usage

```python
from continuous.models import Reference

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Reference = "live_app"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"live_app"`
- `"screenshots"`
