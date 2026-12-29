# PhaseBudgetRole

The budget for a role on a project phase, or on the project\'s \'No Phase\' budget. Rows can exist whatever the project\'s budget method, as in the app, but only count toward the project\'s budget when its budget method is \'PHASE_AND_ROLE\'. For \'ROLE\' and \'PHASE\' projects estimatedBudget is what the row would be worth, and the phase `budget` ignores it; switching the project to \'PHASE_AND_ROLE\' brings the rows back into its budget.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | Unique identifier for the phase budget role | [default to undefined]
**projectId** | **number** |  | [default to undefined]
**phaseId** | **number** | The phase the role is budgeted against. null is the project\&#39;s \&#39;No Phase\&#39; budget. | [default to undefined]
**roleId** | **number** |  | [default to undefined]
**estimatedMinutes** | **number** | The number of minutes budgeted for the role on the phase. | [default to undefined]
**estimatedBudget** | **number** | The budget in local currency, calculated live as estimatedMinutes / 60 * rate and rounded the same way as the phase &#x60;budget&#x60;. The rate is the project rate for the role, falling back to the project\&#39;s rate card, so summing estimatedBudget across a phase\&#39;s roles, plus the phase\&#39;s &#x60;expensesBudget&#x60;, gives the phase\&#39;s &#x60;budget&#x60;. This differs from the estimatedBudget of a project budget role, which uses the project rate only and rounds half up. A rate change moves estimatedBudget without moving &#x60;updatedAt&#x60;. Only counted toward the phase &#x60;budget&#x60; when the project\&#39;s budget method is \&#39;PHASE_AND_ROLE\&#39;. | [default to undefined]
**createdAt** | **string** | Timestamp of when the object was created. | [default to undefined]
**updatedAt** | **string** | Timestamp of when the object was last updated. | [default to undefined]

## Example

```typescript
import { PhaseBudgetRole } from 'runn-typescript-sdk';

const instance: PhaseBudgetRole = {
    id,
    projectId,
    phaseId,
    roleId,
    estimatedMinutes,
    estimatedBudget,
    createdAt,
    updatedAt,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
