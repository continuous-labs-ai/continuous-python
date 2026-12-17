# ListCloudBoxSnapshotsResponse


## Fields

| Field                                                          | Type                                                           | Required                                                       | Description                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| `data`                                                         | List[[models.CloudBoxSnapshot](../models/cloudboxsnapshot.md)] | :heavy_check_mark:                                             | Snapshots in this page.                                        |
| `next_cursor`                                                  | *Nullable[str]*                                                | :heavy_check_mark:                                             | Cursor for the next page, or null.                             |