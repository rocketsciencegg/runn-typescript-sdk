# RescheduleProjectPhaseRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**startDate** | **string** | The date the phase should start on, in ISO8601 format: YYYY-MM-DD. Must be a weekday unless it matches the phase\&#39;s current start date. | [default to undefined]
**endDate** | **string** | Optional check on the resulting end date, in ISO8601 format: YYYY-MM-DD. When supplied it must equal the end date derived from the move, otherwise the request is rejected without changing anything. Omit it to let the phase keep its current weekday length. | [optional] [default to undefined]

## Example

```typescript
import { RescheduleProjectPhaseRequest } from 'runn-typescript-sdk';

const instance: RescheduleProjectPhaseRequest = {
    startDate,
    endDate,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
