# CreateProjectMilestoneRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **string** | The milestone title. Must be 500 characters or fewer. | [default to undefined]
**icon** | [**CreateProjectMilestoneRequestIcon**](CreateProjectMilestoneRequestIcon.md) |  | [default to undefined]
**note** | **string** | The milestone note. Must be 4000 characters or fewer. | [optional] [default to undefined]
**date** | **string** | Format: YYYY-MM-DD | [default to undefined]

## Example

```typescript
import { CreateProjectMilestoneRequest } from 'runn-typescript-sdk';

const instance: CreateProjectMilestoneRequest = {
    title,
    icon,
    note,
    date,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
