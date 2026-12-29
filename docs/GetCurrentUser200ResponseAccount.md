# GetCurrentUser200ResponseAccount

The account the token acts on. Check this before writing when the user has both a live and a test account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **number** |  | [default to undefined]
**name** | **string** |  | [default to undefined]
**type** | **string** | &#x60;live&#x60; holds real data, &#x60;test&#x60; is a sandbox for trying things out. | [default to undefined]

## Example

```typescript
import { GetCurrentUser200ResponseAccount } from 'runn-typescript-sdk';

const instance: GetCurrentUser200ResponseAccount = {
    id,
    name,
    type,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
