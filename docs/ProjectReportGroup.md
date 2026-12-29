# ProjectReportGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **string** | person for one person\&#39;s or placeholder\&#39;s time on the project, in every role, phase and workstream. otherExpenses for the project\&#39;s other expenses, which have no hours. More kinds can come with more groupBy values. | [default to undefined]
**id** | **number** | The person\&#39;s or placeholder\&#39;s id. null on otherExpenses. | [default to undefined]
**name** | **string** | The person\&#39;s or placeholder\&#39;s name. null on otherExpenses. | [default to undefined]
**isPlaceholder** | **boolean** | true for a placeholder, false for a person. null on otherExpenses. | [optional] [default to undefined]
**tmBenchmark** | **number** | The group\&#39;s part of the project\&#39;s tmBenchmark. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**revenue** | **number** | The group\&#39;s part of the project\&#39;s revenue. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**costs** | **number** | The group\&#39;s part of the project\&#39;s costs. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**profit** | **number** | Revenue less costs. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**margin** | **number** | Profit as a percentage of revenue, so 25 means 25%, and below 0 when costs are more than revenue. null when there is no revenue. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**totalHours** | **number** | The group\&#39;s part of the project\&#39;s totalHours, to 2 decimal places. | [optional] [default to undefined]
**billableHours** | **number** | The group\&#39;s part of the project\&#39;s billableHours, to 2 decimal places. | [optional] [default to undefined]
**nonBillableHours** | **number** | The group\&#39;s part of the project\&#39;s nonBillableHours, to 2 decimal places. | [optional] [default to undefined]
**otherExpensesBudget** | **number** | On otherExpenses, for a project budgeted by role within each phase (PHASE_AND_ROLE), the other expenses budgets it sets in its phases and outside any phase, added up. null on person, when no other expenses budget is set, under any other budget method, and for a non-billable project. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**otherExpensesBudgetRemaining** | **number** | otherExpensesBudget less the project\&#39;s other charges over its whole life, whatever the range. null when otherExpensesBudget is null or 0. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]

## Example

```typescript
import { ProjectReportGroup } from 'runn-typescript-sdk';

const instance: ProjectReportGroup = {
    kind,
    id,
    name,
    isPlaceholder,
    tmBenchmark,
    revenue,
    costs,
    profit,
    margin,
    totalHours,
    billableHours,
    nonBillableHours,
    otherExpensesBudget,
    otherExpensesBudgetRemaining,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
