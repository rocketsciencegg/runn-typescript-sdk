# PersonReportGroupMetricsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**startDate** | **string** | The period\&#39;s first day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**endDate** | **string** | The period\&#39;s last day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**revenue** | **number** | The group\&#39;s part of the person\&#39;s revenue in the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**projectCosts** | **number** | The group\&#39;s part of the person\&#39;s projectCosts in the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**totalHours** | **number** | The group\&#39;s part of the person\&#39;s totalHours in the period, to 2 decimal places. | [optional] [default to undefined]
**billableHours** | **number** | The group\&#39;s part of the person\&#39;s billableHours in the period, to 2 decimal places. | [optional] [default to undefined]
**nonBillableHours** | **number** | The group\&#39;s part of the person\&#39;s nonBillableHours in the period, to 2 decimal places. | [optional] [default to undefined]
**totalUtilization** | **number** | totalHours as a fraction of the person\&#39;s effectiveCapacity in the period (0.83 for 83%), not rounded. Can be negative when time off takes effectiveCapacity below 0, and null when effectiveCapacity is 0. | [optional] [default to undefined]
**billableUtilization** | **number** | billableHours as a fraction of the person\&#39;s effectiveCapacity in the period (0.83 for 83%), not rounded. Can be negative when time off takes effectiveCapacity below 0, and null when effectiveCapacity is 0. | [optional] [default to undefined]

## Example

```typescript
import { PersonReportGroupMetricsInner } from 'runn-typescript-sdk';

const instance: PersonReportGroupMetricsInner = {
    startDate,
    endDate,
    revenue,
    projectCosts,
    totalHours,
    billableHours,
    nonBillableHours,
    totalUtilization,
    billableUtilization,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
