# ActualTimeEntry


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**date** | **string** | The date the actual is for. Format: YYYY-MM-DD | [default to undefined]
**billableMinutes** | **number** | The number of billable minutes to either add to a matching actual or create a new actual with | [default to 0]
**billableNote** | **string** | A note about the billable minutes | [optional] [default to undefined]
**nonbillableNote** | **string** | A note about the nonbillable minutes | [optional] [default to undefined]
**nonbillableMinutes** | **number** | The number of nonbillable minutes to either add to a matching actual or create a new actual with | [default to 0]
**phaseId** | **number** | The optional phase the actual is for. Leaving this undefined will not update the phase id on any existing actual. When phase rescheduling is off, providing &#x60;null&#x60; will clear the phase id and providing a value will update it. When phase rescheduling is on for the account, &#x60;null&#x60; or a value picks the actual for that phase (&#x60;null&#x60; for no phase) and adds the minutes to it, creating it when there is none. Actuals in other phases are left alone. | [optional] [default to undefined]
**personId** | **number** | The person this time entry is for | [default to undefined]
**projectId** | **number** | The project this time entry is for | [default to undefined]
**roleId** | **number** | The role the person was in for the actual | [default to undefined]
**workstreamId** | **number** | The workstream the actual is for. Omitting this field matches an actual on any workstream and leaves that actual\&#39;s workstream unchanged. &#x60;null&#x60; matches only an actual that has no workstream, and ignores actuals with workstreams in its filter. A value matches only an actual on that workstream, and ignores actuals on every other workstream. &#x60;workstreamId&#x60; will not update the existing actual\&#39;s workstream. If nothing matches, the actual is created on the workstream you sent, or with no workstream when the field is omitted or &#x60;null&#x60;, in which case it appears under No Workstream. Where two or more actuals exist for the same date, project, person, and role on different workstreams, omitting this field updates the oldest of them. Send &#x60;workstreamId&#x60; on every request if the project uses workstreams. | [optional] [default to undefined]

## Example

```typescript
import { ActualTimeEntry } from 'runn-typescript-sdk';

const instance: ActualTimeEntry = {
    date,
    billableMinutes,
    billableNote,
    nonbillableNote,
    nonbillableMinutes,
    phaseId,
    personId,
    projectId,
    roleId,
    workstreamId,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
