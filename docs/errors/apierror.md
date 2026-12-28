# APIError

Bad Request


## Fields

| Field                                                                                    | Type                                                                                     | Required                                                                                 | Description                                                                              |
| ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `code`                                                                                   | *str*                                                                                    | :heavy_check_mark:                                                                       | Stable machine-readable error code. It names the condition, not the kind of Box.         |
| `detail`                                                                                 | *str*                                                                                    | :heavy_check_mark:                                                                       | Human-readable error detail.                                                             |
| `records`                                                                                | [OptionalNullable[models.RecordsRefusal]](../models/recordsrefusal.md)                   | :heavy_minus_sign:                                                                       | N/A                                                                                      |
| `validation`                                                                             | [OptionalNullable[models.SpecificationValidation]](../models/specificationvalidation.md) | :heavy_minus_sign:                                                                       | N/A                                                                                      |