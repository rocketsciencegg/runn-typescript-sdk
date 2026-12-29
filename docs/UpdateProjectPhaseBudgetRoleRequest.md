# UpdateProjectPhaseBudgetRoleRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**estimatedMinutes** | **number** | The number of minutes budgeted for the role on the phase, from 0 to 99999999. | [default to undefined]
**estimatedBudget** | **number** | A budget amount instead of estimatedMinutes, stored as minutes at the role\&#39;s rate (project rate, else rate card). Needs a rate. | [default to undefined]

## Example

```typescript
import { UpdateProjectPhaseBudgetRoleRequest } from 'runn-typescript-sdk';

const instance: UpdateProjectPhaseBudgetRoleRequest = {
    estimatedMinutes,
    estimatedBudget,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
