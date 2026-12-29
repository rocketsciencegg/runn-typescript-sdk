# CreateProjectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**emoji** | **string** |  | [optional] [default to undefined]
**name** | **string** |  | [default to undefined]
**isConfirmed** | **boolean** |  | [optional] [default to undefined]
**isTemplate** | **boolean** |  | [optional] [default to undefined]
**budget** | **number** | Budget value in local currency | [optional] [default to undefined]
**expensesBudget** | **number** | Expenses budget value in local currency | [optional] [default to undefined]
**budgetMethod** | **string** | How the project budget is structured: by role (ROLE), by phase (PHASE), or by role within each phase (PHASE_AND_ROLE). As in the app, a non-billable project is always budgeted by role, so it gets ROLE whatever is sent, and switching method keeps the other methods\&#39; budgets for switching back. Changing to PHASE or PHASE_AND_ROLE needs the account\&#39;s plan to include Phase Financials, else 403. Can\&#39;t be sent with fromTemplate. | [optional] [default to undefined]
**noPhaseRevenueBudget** | **number** | The revenue budget of work outside any phase (\&#39;No Phase\&#39;), in local currency, or null for none. Only used when budgetMethod is \&#39;PHASE\&#39;; stored whatever the budget method. Changing it needs the account\&#39;s plan to include Phase Financials, else 403. Can\&#39;t be sent with fromTemplate. | [optional] [default to undefined]
**noPhaseExpensesBudget** | **number** | The Other Expenses budget of work outside any phase (\&#39;No Phase\&#39;), in local currency, or null for none. Only counts toward the budget when budgetMethod is \&#39;PHASE_AND_ROLE\&#39;; stored whatever the budget method. Changing it needs the account\&#39;s plan to include Phase Financials, else 403. Can\&#39;t be sent with fromTemplate. | [optional] [default to undefined]
**clientId** | **number** |  | [default to undefined]
**teamId** | **number** |  | [optional] [default to undefined]
**pricingModel** | **string** | Defaults to \&#39;nb\&#39; for your own company\&#39;s client, and to \&#39;tm\&#39; for any other client | [optional] [default to undefined]
**rateCardId** | **number** | Used to create initial project rates. Uses standard rate card if not specified | [optional] [default to undefined]
**rateType** | **string** | Defaults to account rate type if not specified | [optional] [default to undefined]
**references** | [**Array&lt;Reference&gt;**](Reference.md) |  | [optional] [default to undefined]
**managerIds** | **Set&lt;number&gt;** | List of User IDs that manage the project. | [optional] [default to undefined]
**fromTemplate** | [**CreateProjectRequestAnyOf1FromTemplate**](CreateProjectRequestAnyOf1FromTemplate.md) |  | [default to undefined]

## Example

```typescript
import { CreateProjectRequest } from 'runn-typescript-sdk';

const instance: CreateProjectRequest = {
    emoji,
    name,
    isConfirmed,
    isTemplate,
    budget,
    expensesBudget,
    budgetMethod,
    noPhaseRevenueBudget,
    noPhaseExpensesBudget,
    clientId,
    teamId,
    pricingModel,
    rateCardId,
    rateType,
    references,
    managerIds,
    fromTemplate,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
