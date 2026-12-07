# GetWebboxSnapshotModelRequest


## Fields

| Field                                                                                 | Type                                                                                  | Required                                                                              | Description                                                                           |
| ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| `id`                                                                                  | *str*                                                                                 | :heavy_check_mark:                                                                    | Snapshot ID.                                                                          |
| `if_none_match`                                                                       | *Optional[str]*                                                                       | :heavy_minus_sign:                                                                    | ETags of copies the client holds. When one matches, the response is 304 with no body. |