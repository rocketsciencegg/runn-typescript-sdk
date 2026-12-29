# ActualInput


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date** | **string** | The date this actual is for. Format: YYYY-MM-DD | [default to undefined]
**billableMinutes** | **number** | The number of minutes that are billable. Either this or nonbillableMinutes must be set | [default to 0]
**nonbillableMinutes** | **number** | The number of minutes that are non billable. Either this or billableMinutes must be set | [default to 0]
**billableNote** | **string** | A note about the billable minutes | [optional] [default to undefined]
**nonbillableNote** | **string** | A note about the nonbillable minutes | [optional] [default to undefined]
**phaseId** | **number** | The phase this actual is for, if any. When phase rescheduling is on for the account, the actual for that phase (&#x60;null&#x60; for no phase) is overwritten, or created when there is none. Actuals in other phases are left alone. | [optional] [default to undefined]
**personId** | **number** | The person this actual is for | [default to undefined]
**projectId** | **number** | The project this actual is for | [default to undefined]
**roleId** | **number** | The role the person was in when for this actual | [default to undefined]
**workstreamId** | **number** | The workstream the actual is for. Omitting this field matches an actual on any workstream and leaves that actual\&#39;s workstream unchanged. &#x60;null&#x60; matches only an actual that has no workstream, and ignores actuals with workstreams in its filter. A value matches only an actual on that workstream, and ignores actuals on every other workstream. &#x60;workstreamId&#x60; will not update the existing actual\&#39;s workstream. If nothing matches, the actual is created on the workstream you sent, or with no workstream when the field is omitted or &#x60;null&#x60;, in which case it appears under No Workstream. Where two or more actuals exist for the same date, project, person, and role on different workstreams, omitting this field updates the oldest of them. Send &#x60;workstreamId&#x60; on every request if the project uses workstreams. | [optional] [default to undefined]

## Example

```typescript
import { ActualInput } from 'runn-typescript-sdk';

const instance: ActualInput = {
    date,
    billableMinutes,
    nonbillableMinutes,
    billableNote,
    nonbillableNote,
    phaseId,
    personId,
    projectId,
    roleId,
    workstreamId,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
