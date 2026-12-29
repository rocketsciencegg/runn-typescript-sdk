# PersonReportMetricsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**startDate** | **string** | The period\&#39;s first day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**endDate** | **string** | The period\&#39;s last day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**revenue** | **number** | What billableHours earn: each hour at the project\&#39;s rate for that hour\&#39;s role, 0 where the project has no rate for it. A fixed-price project multiplies that by its budget less other charges, divided by everyone\&#39;s billings across its whole life, so it earns nothing without a budget or once other charges use the budget up. A non-billable project earns nothing. Not rounded. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**projectCosts** | **number** | What every hour in totalHours costs, billable or not, at the person\&#39;s cost per hour on that day: their contract\&#39;s cost, or its role\&#39;s default cost when the contract has none. With only one contract, its cost applies on every day, even outside its dates; with none or several, a day no contract covers costs nothing. Not rounded. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**businessCost** | **number** | The hours in contractCapacity at each contract\&#39;s cost per hour, 0 for a contract with no cost. Time off doesn\&#39;t reduce it. Not rounded. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**totalHours** | **number** | The person\&#39;s hours on any project, whether or not they\&#39;re a member of it. Up to and including today a day counts its logged hours, and after today its scheduled hours; a day with only one of them counts that one. On a tentative project, a day before today counts only its logged hours. A placeholder\&#39;s scheduled hours count from today. Template projects don\&#39;t count. To 2 decimal places. | [optional] [default to undefined]
**billableHours** | **number** | The billable part of totalHours. To 2 decimal places. | [optional] [default to undefined]
**nonBillableHours** | **number** | The non-billable part of totalHours. To 2 decimal places. | [optional] [default to undefined]
**totalUtilization** | **number** | totalHours as a share of effectiveCapacity, not rounded. Can be negative when time off takes effectiveCapacity below 0, and null when effectiveCapacity is 0. As a fraction: 0.83 for 83%. | [optional] [default to undefined]
**billableUtilization** | **number** | billableHours as a share of effectiveCapacity, not rounded. Can be negative when time off takes effectiveCapacity below 0, and null when effectiveCapacity is 0. As a fraction: 0.83 for 83%. | [optional] [default to undefined]
**contractCapacity** | **number** | The hours the person\&#39;s contracts roster in the period: each contract\&#39;s hours per day on the weekdays it works. Days no contract covers add nothing, and a placeholder always has 0. To 2 decimal places. | [optional] [default to undefined]
**effectiveCapacity** | **number** | contractCapacity less time off on the days the person works. Every kind counts here (leave, public holidays and rostered days off), once a day: a full day off takes the contract\&#39;s hours for that day, and a part day its own hours. To 2 decimal places. | [optional] [default to undefined]
**remainingAvailability** | **number** | effectiveCapacity less totalHours, never below 0. To 2 decimal places. | [optional] [default to undefined]
**timeOff** | **number** | Leave and public holidays on the days the person works, in hours, counted as effectiveCapacity counts them. Rostered days off are left out, and so is anything else on a day that has one. 0 on days no contract covers, and always 0 for a placeholder. To 2 decimal places. | [optional] [default to undefined]
**overtime** | **number** | totalHours less effectiveCapacity, never below 0. Always 0 for a placeholder and for someone with no contract in any of the report\&#39;s periods. Someone with a contract in another of the report\&#39;s periods but not this one has all of this period\&#39;s hours as overtime. To 2 decimal places. | [optional] [default to undefined]

## Example

```typescript
import { PersonReportMetricsInner } from 'runn-typescript-sdk';

const instance: PersonReportMetricsInner = {
    startDate,
    endDate,
    revenue,
    projectCosts,
    businessCost,
    totalHours,
    billableHours,
    nonBillableHours,
    totalUtilization,
    billableUtilization,
    contractCapacity,
    effectiveCapacity,
    remainingAvailability,
    timeOff,
    overtime,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
