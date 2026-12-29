# ProjectPhase

Project phases divide your project into smaller sections so you can group similar tasks and assignments together.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | Unique identifier for the phase | [default to undefined]
**name** | **string** | The name of the project phase | [default to undefined]
**color** | **string** | Color of the project phase (hex code) | [default to undefined]
**startDate** | **string** | Start date of the project phase in ISO 8601 format | [default to undefined]
**endDate** | **string** | End date of the phase in ISO 8601 format | [default to undefined]
**updatedAt** | **string** | Timestamp of when the object was last updated. | [default to undefined]
**createdAt** | **string** | Timestamp of when the object was created. | [default to undefined]
**projectId** | **number** | The project the phase is associated with. | [default to undefined]
**budget** | **number** | The budget for the phase. This is returned when the project\&#39;s budget method is set to \&#39;PHASE\&#39; or \&#39;PHASE_AND_ROLE\&#39;, and is null when it is set to \&#39;ROLE\&#39;. For \&#39;PHASE\&#39; it is the phase\&#39;s &#x60;revenueBudget&#x60;; for \&#39;PHASE_AND_ROLE\&#39; it is the estimatedBudget of the phase\&#39;s budget roles plus its &#x60;expensesBudget&#x60;. Note: for \&#39;PHASE_AND_ROLE\&#39; the budget is derived from role estimates and rates held on related records, so it can change without updating the phase\&#39;s &#x60;updatedAt&#x60; and is therefore not picked up by the &#x60;modifiedAfter&#x60; filter. | [default to undefined]
**revenueBudget** | **number** | The revenue budget entered for the phase, in local currency. Only used when the project\&#39;s budget method is \&#39;PHASE\&#39;, where it is the phase\&#39;s &#x60;budget&#x60;. null when none is set. | [default to undefined]
**expensesBudget** | **number** | The Other Expenses budget of the phase, in local currency. Only used when the project\&#39;s budget method is \&#39;PHASE_AND_ROLE\&#39;, where it is added to the phase\&#39;s role budgets to give its &#x60;budget&#x60;. null when none is set. | [default to undefined]

## Example

```typescript
import { ProjectPhase } from 'runn-typescript-sdk';

const instance: ProjectPhase = {
    id,
    name,
    color,
    startDate,
    endDate,
    updatedAt,
    createdAt,
    projectId,
    budget,
    revenueBudget,
    expensesBudget,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
