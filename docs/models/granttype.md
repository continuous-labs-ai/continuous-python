# GrantType

How the API gets each access token: client_credentials, or refresh_token, with the refresh token a person's consent gave.

## Example Usage

```python
from continuous.models import GrantType

# Open enum: unrecognized values are captured as UnrecognizedStr
value: GrantType = "client_credentials"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"client_credentials"`
- `"refresh_token"`
