# PersonReport

A person or placeholder in the People report. resourcingRequest: Where the placeholder\'s person request has got to. null for a person, or for a placeholder with no person request.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** | The person\&#39;s id. | [default to undefined]
**name** | **string** | The person\&#39;s first and last name. | [default to undefined]
**isArchived** | **boolean** | Whether the person or placeholder is active or archived. true for archived, false for active. | [optional] [default to undefined]
**isPlaceholder** | **boolean** | Whether this is a person or a placeholder. true for a placeholder, false for a person. | [optional] [default to undefined]
**contracts** | [**Array&lt;PersonReportContractsInner&gt;**](PersonReportContractsInner.md) | The person\&#39;s contracts, oldest first. Only those that overlap the report\&#39;s periods, and with contractRoleId or contractEmploymentType, only those the filters keep. | [optional] [default to undefined]
**resourcingRequest** | [**PersonRequestStatus**](PersonRequestStatus.md) |  | [optional] [default to undefined]
**metrics** | [**Array&lt;PersonReportMetricsInner&gt;**](PersonReportMetricsInner.md) | The figures for each period, earliest first. Always there, with or without fields. | [optional] [default to undefined]
**children** | [**Array&lt;PersonReportGroup&gt;**](PersonReportGroup.md) | Only with groupBy&#x3D;personName,projectName: the figures under the person, as the People report (new) in the app shows them, a group for each project they have time on in the periods, in project name order. Before them there can be a noProject group, the app\&#39;s (No Project) row: a person has it when they have no time in the periods, or a contract in them that none of their time falls on, and a placeholder only when it has time in the periods and a contract in them that none of that time falls on. The groups\&#39; revenue and projectCosts add up to the person\&#39;s in each period, and their hours nearly do: each group\&#39;s are rounded to 2 decimal places, so their sum can be off the person\&#39;s by up to 0.01 a group. The person\&#39;s businessCost, capacity, time off, overtime and remaining availability aren\&#39;t split among the groups. Empty when there are none, as for a placeholder with no time in the periods. | [optional] [default to undefined]

## Example

```typescript
import { PersonReport } from 'runn-typescript-sdk';

const instance: PersonReport = {
    id,
    name,
    isArchived,
    isPlaceholder,
    contracts,
    resourcingRequest,
    metrics,
    children,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
