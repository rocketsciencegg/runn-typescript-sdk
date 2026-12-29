# TotalCount

How many results match the filters. Only present when the request sets `includeTotal=true`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**count** | **number** | The number of results matching the filters across all pages, ignoring &#x60;cursor&#x60; and &#x60;limit&#x60;. Never more than 10000. | [default to undefined]
**isCapped** | **boolean** | True when more than 10000 results match, in which case &#x60;count&#x60; is 10000 and the real number is higher. | [default to undefined]

## Example

```typescript
import { TotalCount } from 'runn-typescript-sdk';

const instance: TotalCount = {
    count,
    isCapped,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
