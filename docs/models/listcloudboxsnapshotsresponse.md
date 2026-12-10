# ListCloudBoxSnapshotsResponse


## Fields

| Field                                                          | Type                                                           | Required                                                       | Description                                                    |
| -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------- |
| `next_cursor`                                                  | *Nullable[str]*                                                | :heavy_check_mark:                                             | Cursor for the next page, or null.                             |
| `snapshots`                                                    | List[[models.CloudBoxSnapshot](../models/cloudboxsnapshot.md)] | :heavy_check_mark:                                             | Snapshots in this page, newest first.                          |