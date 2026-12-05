# ListWebboxRecordsRequest


## Fields

| Field                                                       | Type                                                        | Required                                                    | Description                                                 |
| ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- | ----------------------------------------------------------- |
| `id`                                                        | *str*                                                       | :heavy_check_mark:                                          | Box ID.                                                     |
| `entity`                                                    | *str*                                                       | :heavy_check_mark:                                          | Name of an entity of the Box's model.                       |
| `cursor`                                                    | *Optional[str]*                                             | :heavy_minus_sign:                                          | Opaque next_cursor value from a previous page.              |
| `limit`                                                     | *Optional[int]*                                             | :heavy_minus_sign:                                          | Page size. Values below 1 use 50. Values above 200 use 200. |