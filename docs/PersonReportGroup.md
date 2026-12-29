# PersonReportGroup


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**kind** | **string** | project for the person\&#39;s time on one project, in every role, phase and workstream. noProject for the app\&#39;s (No Project) row, which has no hours or money. More kinds can come with more groupBy values. | [default to undefined]
**id** | **number** | The project\&#39;s id. null on noProject. | [default to undefined]
**name** | **string** | The project\&#39;s name. null on noProject. | [default to undefined]
**metrics** | [**Array&lt;PersonReportGroupMetricsInner&gt;**](PersonReportGroupMetricsInner.md) | The group\&#39;s figures in the same periods as the person\&#39;s metrics, earliest first. Always there, with or without fields. | [optional] [default to undefined]

## Example

```typescript
import { PersonReportGroup } from 'runn-typescript-sdk';

const instance: PersonReportGroup = {
    kind,
    id,
    name,
    metrics,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
