# ListProjectReports200ResponseRange

The days the figures cover: the range sent, widened to whole periods with periodType, or the default periods with periodType and no range. null for the whole-life Overview, when neither a range nor periodType was sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**startDate** | **string** | The first day covered | [default to undefined]
**endDate** | **string** | The last day covered | [default to undefined]

## Example

```typescript
import { ListProjectReports200ResponseRange } from 'runn-typescript-sdk';

const instance: ListProjectReports200ResponseRange = {
    startDate,
    endDate,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
