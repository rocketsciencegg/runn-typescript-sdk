# CreateCheckboxCustomFieldRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** |  | [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**model** | **string** | The field type of the custom field | [default to undefined]
**appliesTo** | **string** | Who a People custom field shows for: &#x60;PEOPLE_ONLY&#x60; for people only, &#x60;PLACEHOLDERS_ONLY&#x60; for placeholders only, or &#x60;PEOPLE_AND_PLACEHOLDERS&#x60; for both. Projects custom fields are always &#x60;PEOPLE_AND_PLACEHOLDERS&#x60;. It can\&#39;t be changed after the field is created. | [optional] [default to AppliesToEnum_PeopleAndPlaceholders]
**required** | **boolean** |  | [default to false]
**showInPlanner** | **boolean** |  | [default to false]
**filterableInPlanner** | **boolean** |  | [default to true]

## Example

```typescript
import { CreateCheckboxCustomFieldRequest } from 'runn-typescript-sdk';

const instance: CreateCheckboxCustomFieldRequest = {
    name,
    description,
    model,
    appliesTo,
    required,
    showInPlanner,
    filterableInPlanner,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
