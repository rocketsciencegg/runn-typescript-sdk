# UpdateUserRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**peopleTeams** | [**Set&lt;CreateInvitationRequestAllOfPeopleTeamsInner&gt;**](CreateInvitationRequestAllOfPeopleTeamsInner.md) | Teams whose members this restricted people manager can manage. An empty array revokes every team grant; omitting the field leaves them untouched. Sending this field, including an empty array, returns 403 when the account does not have the feature. | [optional] [default to undefined]

## Example

```typescript
import { UpdateUserRequest } from 'runn-typescript-sdk';

const instance: UpdateUserRequest = {
    peopleTeams,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
