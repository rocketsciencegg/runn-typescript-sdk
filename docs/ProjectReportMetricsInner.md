# ProjectReportMetricsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**startDate** | **string** | The period\&#39;s first day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**endDate** | **string** | The period\&#39;s last day, inclusive. Format: YYYY-MM-DD | [default to undefined]
**tmBenchmark** | **number** | tmBenchmark over the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**revenue** | **number** | revenue over the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**costs** | **number** | costs over the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**profit** | **number** | profit over the period. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**margin** | **number** | margin over the period. Profit as a percentage of revenue, so 25 means 25%, and below 0 when costs are more than revenue. null when there is no revenue. Left out, and named in hiddenFields, when the caller can\&#39;t see it. | [optional] [default to undefined]
**totalHours** | **number** | totalHours over the period, to 2 decimal places. | [optional] [default to undefined]
**billableHours** | **number** | billableHours over the period, to 2 decimal places. | [optional] [default to undefined]
**nonBillableHours** | **number** | nonBillableHours over the period, to 2 decimal places. | [optional] [default to undefined]

## Example

```typescript
import { ProjectReportMetricsInner } from 'runn-typescript-sdk';

const instance: ProjectReportMetricsInner = {
    startDate,
    endDate,
    tmBenchmark,
    revenue,
    costs,
    profit,
    margin,
    totalHours,
    billableHours,
    nonBillableHours,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
