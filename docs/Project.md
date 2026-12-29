# Project


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** |  | [default to undefined]
**name** | **string** |  | [default to undefined]
**isTemplate** | **boolean** |  | [default to undefined]
**isArchived** | **boolean** |  | [default to undefined]
**isConfirmed** | **boolean** |  | [default to undefined]
**pricingModel** | **string** |  | [default to undefined]
**rateType** | **string** |  | [default to undefined]
**budgetMethod** | **string** | How the project budget is structured. One of ROLE, PHASE, or PHASE_AND_ROLE. | [default to undefined]
**teamId** | **number** |  | [default to undefined]
**budget** | **number** |  | [default to undefined]
**expensesBudget** | **number** |  | [default to undefined]
**noPhaseRevenueBudget** | **number** | The revenue budget of work outside any phase (\&#39;No Phase\&#39;), in local currency. Only used when budgetMethod is \&#39;PHASE\&#39;. null when none is set. | [default to undefined]
**noPhaseExpensesBudget** | **number** | The Other Expenses budget of work outside any phase (\&#39;No Phase\&#39;), in local currency. Only used when budgetMethod is \&#39;PHASE_AND_ROLE\&#39;, where it is added to the \&#39;No Phase\&#39; role budgets. null when none is set. | [default to undefined]
**references** | [**Array&lt;Reference&gt;**](Reference.md) |  | [default to undefined]
**clientId** | **number** |  | [default to undefined]
**rateCardId** | **number** |  | [default to undefined]
**customFields** | [**PersonCustomFields**](PersonCustomFields.md) |  | [default to undefined]
**managerIds** | **Array&lt;number&gt;** |  | [default to undefined]
**tags** | [**Array&lt;Tag&gt;**](Tag.md) |  | [default to undefined]
**createdAt** | **string** | Timestamp of when the object was created. | [default to undefined]
**updatedAt** | **string** | Timestamp of when the object was last updated. | [default to undefined]

## Example

```typescript
import { Project } from 'runn-typescript-sdk';

const instance: Project = {
    id,
    name,
    isTemplate,
    isArchived,
    isConfirmed,
    pricingModel,
    rateType,
    budgetMethod,
    teamId,
    budget,
    expensesBudget,
    noPhaseRevenueBudget,
    noPhaseExpensesBudget,
    references,
    clientId,
    rateCardId,
    customFields,
    managerIds,
    tags,
    createdAt,
    updatedAt,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
