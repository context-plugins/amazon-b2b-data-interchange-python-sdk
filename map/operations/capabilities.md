<!-- Generated file — do not edit; regenerated with the SDK. -->

# Capabilities — operations

Accessor: `client.capabilities` · Source: `amazon_b2b_data_interchange/apis/capabilities.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.capabilities.create_capability

- **Route**: `POST /#CreateCapability`
- **Auth**: `sigv4`
- **Signature**: `def create_capability(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCapabilityErrorBody]`
- **Error**: `CreateCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target.py` |
| `CreateCapabilityErrorBody` | `amazon_b2b_data_interchange/errors/create_capability_error.py` |

### client.capabilities.delete_capability

- **Route**: `POST /#DeleteCapability`
- **Auth**: `sigv4`
- **Signature**: `def delete_capability(x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCapabilityErrorBody]`
- **Error**: `DeleteCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCapabilityOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_delete_capability.py` |
| `DeleteCapabilityErrorBody` | `amazon_b2b_data_interchange/errors/delete_capability_error.py` |

### client.capabilities.get_capability

- **Route**: `POST /#GetCapability`
- **Auth**: `sigv4`
- **Signature**: `def get_capability(x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCapabilityErrorBody]`
- **Error**: `GetCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCapabilityOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_get_capability.py` |
| `GetCapabilityErrorBody` | `amazon_b2b_data_interchange/errors/get_capability_error.py` |

### client.capabilities.list_capabilities

- **Route**: `POST /#ListCapabilities`
- **Auth**: `sigv4`
- **Signature**: `def list_capabilities(x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCapabilitiesErrorBody]`
- **Error**: `ListCapabilitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCapabilitiesOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_list_capabilities.py` |
| `ListCapabilitiesErrorBody` | `amazon_b2b_data_interchange/errors/list_capabilities_error.py` |

### client.capabilities.update_capability

- **Route**: `POST /#UpdateCapability`
- **Auth**: `sigv4`
- **Signature**: `def update_capability(x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCapabilityErrorBody]`
- **Error**: `UpdateCapabilityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCapabilityOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_update_capability.py` |
| `UpdateCapabilityErrorBody` | `amazon_b2b_data_interchange/errors/update_capability_error.py` |

