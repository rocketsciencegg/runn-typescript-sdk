# UpdateProjectPhaseRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** | The name of the project phase. Must be between 1 and 500 characters long. | [optional] [default to undefined]
**startDate** | **string** | The start date of the project phase in ISO8061 format: YYYY-MM-DD | [optional] [default to undefined]
**endDate** | **string** | The end date of the project phase in ISO8061 format: YYYY-MM-DD | [optional] [default to undefined]
**color** | **string** | Hex color of the phase. Only a subset of colors is allowed. | [optional] [default to ColorEnum__67D0D5]
**revenueBudget** | **number** | The phase\&#39;s revenue budget in local currency, or null for none. Only used when the project\&#39;s budget method is \&#39;PHASE\&#39;; stored whatever the budget method. Changing it needs the account\&#39;s plan to include Phase Financials, else 403. | [optional] [default to undefined]
**expensesBudget** | **number** | The phase\&#39;s Other Expenses budget in local currency, or null for none. Only counts toward the budget when the project\&#39;s budget method is \&#39;PHASE_AND_ROLE\&#39;; stored whatever the budget method. Changing it needs the account\&#39;s plan to include Phase Financials, else 403. | [optional] [default to undefined]

## Example

```typescript
import { UpdateProjectPhaseRequest } from 'runn-typescript-sdk';

const instance: UpdateProjectPhaseRequest = {
    name,
    startDate,
    endDate,
    color,
    revenueBudget,
    expensesBudget,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
