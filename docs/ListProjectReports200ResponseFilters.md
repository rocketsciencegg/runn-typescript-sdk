# ListProjectReports200ResponseFilters

The filters that chose the projects listed, with the defaults filled in for the ones not sent. Not there with ids, which chooses the projects itself.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**includeArchived** | **boolean** | Whether archived projects are listed | [default to undefined]
**isConfirmed** | **Array&lt;boolean&gt;** | The projects listed: true for confirmed projects and false for tentative ones, sorted, each once. [true] when isConfirmed isn\&#39;t sent. | [default to undefined]
**clientId** | **Array&lt;number&gt;** | The clients whose projects are listed, sorted, each once. Only there when sent. | [optional] [default to undefined]
**teamId** | **Array&lt;number&gt;** | The teams whose projects are listed, sorted, each once. Only there when sent. | [optional] [default to undefined]
**pricingModel** | **Array&lt;string&gt;** | The pricing models of the projects listed, sorted, each once. Only there when sent. | [optional] [default to undefined]
**tagId** | **Array&lt;number&gt;** | The project tags sent, sorted, each once. Only there when sent. | [optional] [default to undefined]
**managerId** | **Array&lt;number&gt;** | The users sent, sorted, each once. Only there when sent. | [optional] [default to undefined]

## Example

```typescript
import { ListProjectReports200ResponseFilters } from 'runn-typescript-sdk';

const instance: ListProjectReports200ResponseFilters = {
    includeArchived,
    isConfirmed,
    clientId,
    teamId,
    pricingModel,
    tagId,
    managerId,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
