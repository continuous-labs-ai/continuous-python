# ListBoxRecordsResponse


## Fields

| Field                               | Type                                | Required                            | Description                         |
| ----------------------------------- | ----------------------------------- | ----------------------------------- | ----------------------------------- |
| `next_cursor`                       | *Nullable[str]*                     | :heavy_check_mark:                  | Cursor for the next page, or null.  |
| `records`                           | List[Dict[str, *Any*]]              | :heavy_check_mark:                  | Records in this page, in key order. |