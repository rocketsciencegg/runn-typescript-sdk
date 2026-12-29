# ListPersonReports200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**values** | [**Array&lt;PersonReport&gt;**](PersonReport.md) |  | [default to undefined]
**nextCursor** | **string** |  | [default to undefined]
**today** | **string** | The day the figures are for | [default to undefined]
**range** | [**ListPersonReports200ResponseRange**](ListPersonReports200ResponseRange.md) |  | [default to undefined]
**includeTentativeWork** | **boolean** | Whether the figures count work on tentative projects: includeTentativeWork as sent, or true when left out. Always there, with ids too. | [default to undefined]
**hiddenFields** | **Array&lt;string&gt;** | The fields this response leaves out because the caller can\&#39;t see them, wherever they would have been: on the rows, in their metrics, in their children or in the children\&#39;s metrics. With fields, only the ones fields names. Each name comes once, sorted. Only there when it names some. | [optional] [default to undefined]
**filters** | [**ListPersonReports200ResponseFilters**](ListPersonReports200ResponseFilters.md) |  | [optional] [default to undefined]

## Example

```typescript
import { ListPersonReports200Response } from 'runn-typescript-sdk';

const instance: ListPersonReports200Response = {
    values,
    nextCursor,
    today,
    range,
    includeTentativeWork,
    hiddenFields,
    filters,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
