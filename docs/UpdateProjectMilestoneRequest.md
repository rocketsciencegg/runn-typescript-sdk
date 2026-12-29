# UpdateProjectMilestoneRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **string** | The milestone title. Must be 500 characters or fewer. | [optional] [default to undefined]
**icon** | [**CreateProjectMilestoneRequestIcon**](CreateProjectMilestoneRequestIcon.md) |  | [optional] [default to undefined]
**note** | **string** | The milestone note. Must be 4000 characters or fewer. | [optional] [default to undefined]
**date** | **string** | Format: YYYY-MM-DD | [optional] [default to undefined]

## Example

```typescript
import { UpdateProjectMilestoneRequest } from 'runn-typescript-sdk';

const instance: UpdateProjectMilestoneRequest = {
    title,
    icon,
    note,
    date,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
