# BuildWaitingType

paused after a pause; live_credentials until the credentials credential_ids names are refreshed; live_rate_limit until the live system's rate limit resets; unavailable until a service the build could not reach is back; time_limit until a resume adds time with add_seconds.

## Example Usage

```python
from continuous.models import BuildWaitingType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BuildWaitingType = "paused"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"paused"`
- `"live_credentials"`
- `"live_rate_limit"`
- `"unavailable"`
- `"time_limit"`
