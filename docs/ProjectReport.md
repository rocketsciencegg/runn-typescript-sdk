# ProjectReport


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | The project\&#39;s id. | [default to undefined]
**name** | **string** | The project\&#39;s name. | [default to undefined]
**clientName** | **string** | The name of the project\&#39;s client. | [optional] [default to undefined]
**isArchived** | **boolean** | Whether the project is active or archived. true for archived, false for active. | [optional] [default to undefined]
**isConfirmed** | **boolean** | Whether the project is confirmed or tentative. true for confirmed, false for tentative. | [optional] [default to undefined]
**pricingModel** | **string** | How the project is priced: time and materials, fixed price or non-billable. tm for time and materials, fp for fixed price, nb for non-billable. | [optional] [default to undefined]
**budgetMethod** | **string** | How the budget is set: by role, by phase, or by role within each phase. null for a non-billable project. ROLE means by role, PHASE by phase, and PHASE_AND_ROLE by role within each phase. | [optional] [default to undefined]
**projectBudget** | **number** | The project\&#39;s budget, 0 when it has none. null for a non-billable project. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**projectBudgetRemaining** | **number** | The budget less the time and materials benchmark over the project\&#39;s whole life, whatever the range, or the whole budget for a non-billable project. null when the project has no budget. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**phaseRoleBudget** | **number** | What the budget method adds up: by role, the roles\&#39; budgeted hours at their rates plus the expenses budget; by phase, the phases\&#39; revenue budgets; by role within each phase, the hours budgeted to roles in each phase at their rates plus the phases\&#39; expenses budgets. 0 when none is set. null for a non-billable project. budgetMethod gives the method: ROLE for by role, PHASE for by phase, PHASE_AND_ROLE for by role within each phase. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**phaseRoleBudgetRemaining** | **number** | phaseRoleBudget less the time and materials benchmark over the project\&#39;s whole life, whatever the range. null for a non-billable project, or when phaseRoleBudget is 0. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**phaseRoleBudgetHours** | **number** | The hours budgeted to the project\&#39;s roles. null for a project budgeted by phase. To 2 decimal places. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**phaseRoleBudgetRemainingHours** | **number** | The budgeted hours less the hours counted against them over the project\&#39;s whole life, whatever the range: billable hours, or every hour for a non-billable project. null when no hours are budgeted. To 2 decimal places. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**tmBenchmark** | **number** | The project\&#39;s billable hours at its rates, plus other charges. 0 for a non-billable project. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**revenue** | **number** | What the project earns. Time and materials earns its billings and other charges; fixed price earns its billings scaled to the budget, plus other charges, and nothing without a budget (the scale comes from the project\&#39;s whole life, so a range earns its billings\&#39; share of what the budget leaves after other charges); non-billable earns nothing. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**costs** | **number** | What the project\&#39;s people and other expenses cost. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**profit** | **number** | Revenue less costs. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**margin** | **number** | Profit as a percentage of revenue, so 25 means 25%, and below 0 when costs are more than revenue. null when there is no revenue. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**totalHours** | **number** | Hours on the project. Up to and including today a day counts its logged hours, and after today its scheduled hours; a day with only one of them counts that one. A tentative project\&#39;s days before today don\&#39;t count. To 2 decimal places. | [optional] [default to undefined]
**billableHours** | **number** | The billable part of totalHours. To 2 decimal places. | [optional] [default to undefined]
**nonBillableHours** | **number** | The non-billable part of totalHours. To 2 decimal places. | [optional] [default to undefined]
**metrics** | [**Array&lt;ProjectReportMetricsInner&gt;**](ProjectReportMetricsInner.md) | Only with periodType: the figures for each period, earliest first. Each period\&#39;s figures are what the report gives over a range of just that period. | [optional] [default to undefined]
**children** | [**Array&lt;ProjectReportGroup&gt;**](ProjectReportGroup.md) | Only with groupBy&#x3D;projectName,personName: the figures under the project, as the Project report (new) in the app shows them, a group for each person or placeholder in name order, then one for the other expenses. Over a range, a person with no time in it is left out, but a placeholder with time on the project at any point comes with zeros. The other expenses group is there when the project has an other expense on any day, or an other expenses budget under PHASE_AND_ROLE, with zeros when none of its expenses are in the range. The groups\&#39; tmBenchmark, revenue, costs and profit add up to the project\&#39;s for the same today and range, and their hours nearly do: each group\&#39;s are rounded to 2 decimal places, so their sum can be off the project\&#39;s by up to 0.01 a group. The project\&#39;s budgets aren\&#39;t split among the groups. Empty when there are none, as for a project with no work. | [optional] [default to undefined]

## Example

```typescript
import { ProjectReport } from 'runn-typescript-sdk';

const instance: ProjectReport = {
    id,
    name,
    clientName,
    isArchived,
    isConfirmed,
    pricingModel,
    budgetMethod,
    projectBudget,
    projectBudgetRemaining,
    phaseRoleBudget,
    phaseRoleBudgetRemaining,
    phaseRoleBudgetHours,
    phaseRoleBudgetRemainingHours,
    tmBenchmark,
    revenue,
    costs,
    profit,
    margin,
    totalHours,
    billableHours,
    nonBillableHours,
    metrics,
    children,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
