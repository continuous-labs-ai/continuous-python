# ListCloudBoxesResponse


## Fields

| Field                                          | Type                                           | Required                                       | Description                                    |
| ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- |
| `cloudboxes`                                   | List[[models.CloudBox](../models/cloudbox.md)] | :heavy_check_mark:                             | Cloud Boxes in this page, newest first.        |
| `next_cursor`                                  | *Nullable[str]*                                | :heavy_check_mark:                             | Cursor for the next page, or null.             |