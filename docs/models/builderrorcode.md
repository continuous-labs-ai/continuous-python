# BuildErrorCode

Stable failure code. live_credential_rejected and live_rate_limited are builds that waited for their live system and were not resumed within 7 days.

## Example Usage

```python
from continuous.models import BuildErrorCode

# Open enum: unrecognized values are captured as UnrecognizedStr
value: BuildErrorCode = "specification_invalid"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"specification_invalid"`
- `"live_credential_rejected"`
- `"live_rate_limited"`
- `"service_unavailable"`
- `"time_limit"`
- `"build_failed"`
