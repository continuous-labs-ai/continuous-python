# GetCloudBoxResponseStatus

Current status. starting until the Cloud Box first runs. running serves requests. stopping means its state is being saved, and requests are refused; stopped means its state is saved, and it does not count toward the workspace's limit of running Cloud Boxes until you start it.

## Example Usage

```python
from continuous.models import GetCloudBoxResponseStatus

# Open enum: unrecognized values are captured as UnrecognizedStr
value: GetCloudBoxResponseStatus = "starting"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"starting"`
- `"running"`
- `"stopping"`
- `"stopped"`
