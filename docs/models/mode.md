# Mode

merge, the default, writes each record in place of the record of its key and keeps the others; replace first removes each record of an entity the import names whose key no record of the import holds, then writes the records as merge does. An import that would remove the record of the Box's default actor is refused, unless it includes that record or names another in actor.

## Example Usage

```python
from continuous.models import Mode

# Open enum: unrecognized values are captured as UnrecognizedStr
value: Mode = "merge"
```


## Values

This is an open enum. Unrecognized values will not fail type checks.

- `"merge"`
- `"replace"`
