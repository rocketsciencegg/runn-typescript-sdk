# ListPersonReports200ResponseFilters

The filters that chose the people and placeholders listed, with the defaults filled in for the ones not sent. Not there with ids, which chooses them itself.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**includeArchived** | **boolean** | Whether archived people and placeholders are listed | [default to undefined]
**includePlaceholders** | **boolean** | Whether placeholders are listed | [default to undefined]
**teamId** | **Array&lt;number&gt;** | The teams whose people and placeholders are listed, sorted, each once. Only there when sent. | [optional] [default to undefined]
**tagId** | **Array&lt;number&gt;** | The people tags sent, sorted, each once. Only there when sent. | [optional] [default to undefined]
**managerId** | **Array&lt;number&gt;** | The users sent, sorted, each once. Only there when sent. | [optional] [default to undefined]
**contractRoleId** | **Array&lt;number&gt;** | The roles sent, sorted, each once. Only there when sent. | [optional] [default to undefined]
**contractEmploymentType** | **Array&lt;string&gt;** | The employment types sent, sorted, each once. Only there when sent. | [optional] [default to undefined]

## Example

```typescript
import { ListPersonReports200ResponseFilters } from 'runn-typescript-sdk';

const instance: ListPersonReports200ResponseFilters = {
    includeArchived,
    includePlaceholders,
    teamId,
    tagId,
    managerId,
    contractRoleId,
    contractEmploymentType,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
