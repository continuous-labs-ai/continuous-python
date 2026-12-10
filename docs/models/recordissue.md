# RecordIssue


## Fields

| Field                                                                                   | Type                                                                                    | Required                                                                                | Description                                                                             |
| --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `message`                                                                               | *str*                                                                                   | :heavy_check_mark:                                                                      | Why the part is refused.                                                                |
| `pointer`                                                                               | *str*                                                                                   | :heavy_check_mark:                                                                      | JSON pointer to the refused part of the request, such as /entities/messages/12/channel. |