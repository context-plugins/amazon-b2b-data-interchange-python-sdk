<!-- Generated file — do not edit; regenerated with the SDK. -->

# Profiles — operations

Accessor: `client.profiles` · Source: `amazon_b2b_data_interchange/apis/profiles.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.profiles.create_profile

- **Route**: `POST /#CreateProfile`
- **Auth**: `sigv4`
- **Signature**: `def create_profile(x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateProfileErrorBody]`
- **Error**: `CreateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_profiles_api.py` |
| `CreateProfileErrorBody` | `amazon_b2b_data_interchange/errors/create_profile_error.py` |

### client.profiles.delete_profile

- **Route**: `POST /#DeleteProfile`
- **Auth**: `sigv4`
- **Signature**: `def delete_profile(x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteProfileErrorBody]`
- **Error**: `DeleteProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteProfileOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_delete_profile.py` |
| `DeleteProfileErrorBody` | `amazon_b2b_data_interchange/errors/delete_profile_error.py` |

### client.profiles.get_profile

- **Route**: `POST /#GetProfile`
- **Auth**: `sigv4`
- **Signature**: `def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProfileErrorBody]`
- **Error**: `GetProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProfileOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_get_profile.py` |
| `GetProfileErrorBody` | `amazon_b2b_data_interchange/errors/get_profile_error.py` |

### client.profiles.list_profiles

- **Route**: `POST /#ListProfiles`
- **Auth**: `sigv4`
- **Signature**: `def list_profiles(x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListProfilesErrorBody]`
- **Error**: `ListProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListProfilesOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_list_profiles.py` |
| `ListProfilesErrorBody` | `amazon_b2b_data_interchange/errors/list_profiles_error.py` |

### client.profiles.update_profile

- **Route**: `POST /#UpdateProfile`
- **Auth**: `sigv4`
- **Signature**: `def update_profile(x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProfileErrorBody]`
- **Error**: `UpdateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProfileOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_update_profile.py` |
| `UpdateProfileErrorBody` | `amazon_b2b_data_interchange/errors/update_profile_error.py` |

