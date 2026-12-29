# ProjectOtherExpense1

A non-labour expense for a project.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cost** | **number** | How much the item costs for your business (in your account\&#39;s currency). | [optional] [default to undefined]
**charge** | **number** | How much you are charging your clients for the item (in your account\&#39;s currency). | [optional] [default to undefined]
**name** | **string** | The item or service that was purchased. | [optional] [default to undefined]
**date** | **string** | The date the expense was incurred. | [optional] [default to undefined]
**phaseId** | **number** | A phase of the project, or null for No Phase. Needs Phase Financials. | [optional] [default to undefined]

## Example

```typescript
import { ProjectOtherExpense1 } from 'runn-typescript-sdk';

const instance: ProjectOtherExpense1 = {
    cost,
    charge,
    name,
    date,
    phaseId,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
