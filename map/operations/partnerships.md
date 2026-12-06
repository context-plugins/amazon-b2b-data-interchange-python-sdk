<!-- Generated file — do not edit; regenerated with the SDK. -->

# Partnerships — operations

Accessor: `client.partnerships` · Source: `amazon_b2b_data_interchange/apis/partnerships.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.partnerships.create_partnership

- **Route**: `POST /#CreatePartnership`
- **Auth**: `sigv4`
- **Signature**: `def create_partnership(x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePartnershipErrorBody]`
- **Error**: `CreatePartnershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_partnerships_api.py` |
| `CreatePartnershipErrorBody` | `amazon_b2b_data_interchange/errors/create_partnership_error.py` |

### client.partnerships.delete_partnership

- **Route**: `POST /#DeletePartnership`
- **Auth**: `sigv4`
- **Signature**: `def delete_partnership(x_amz_target: XAmzTargetDeletePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePartnershipErrorBody]`
- **Error**: `DeletePartnershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePartnershipOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_delete_partnership.py` |
| `DeletePartnershipErrorBody` | `amazon_b2b_data_interchange/errors/delete_partnership_error.py` |

### client.partnerships.get_partnership

- **Route**: `POST /#GetPartnership`
- **Auth**: `sigv4`
- **Signature**: `def get_partnership(x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPartnershipErrorBody]`
- **Error**: `GetPartnershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPartnershipOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_get_partnership.py` |
| `GetPartnershipErrorBody` | `amazon_b2b_data_interchange/errors/get_partnership_error.py` |

### client.partnerships.list_partnerships

- **Route**: `POST /#ListPartnerships`
- **Auth**: `sigv4`
- **Signature**: `def list_partnerships(x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPartnershipsErrorBody]`
- **Error**: `ListPartnershipsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPartnershipsOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_list_partnerships.py` |
| `ListPartnershipsErrorBody` | `amazon_b2b_data_interchange/errors/list_partnerships_error.py` |

### client.partnerships.update_partnership

- **Route**: `POST /#UpdatePartnership`
- **Auth**: `sigv4`
- **Signature**: `def update_partnership(x_amz_target: XAmzTargetUpdatePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePartnershipErrorBody]`
- **Error**: `UpdatePartnershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePartnershipOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_update_partnership.py` |
| `UpdatePartnershipErrorBody` | `amazon_b2b_data_interchange/errors/update_partnership_error.py` |

