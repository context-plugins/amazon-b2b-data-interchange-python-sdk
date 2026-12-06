<!-- Generated file — do not edit; regenerated with the SDK. -->

# Transformers — operations

Accessor: `client.transformers` · Source: `amazon_b2b_data_interchange/apis/transformers.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.transformers.create_transformer

- **Route**: `POST /#CreateTransformer`
- **Auth**: `sigv4`
- **Signature**: `def create_transformer(x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTransformerErrorBody]`
- **Error**: `CreateTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_transformers_api.py` |
| `CreateTransformerErrorBody` | `amazon_b2b_data_interchange/errors/create_transformer_error.py` |

### client.transformers.delete_transformer

- **Route**: `POST /#DeleteTransformer`
- **Auth**: `sigv4`
- **Signature**: `def delete_transformer(x_amz_target: XAmzTargetDeleteTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTransformerErrorBody]`
- **Error**: `DeleteTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTransformerOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_delete_transformer.py` |
| `DeleteTransformerErrorBody` | `amazon_b2b_data_interchange/errors/delete_transformer_error.py` |

### client.transformers.get_transformer

- **Route**: `POST /#GetTransformer`
- **Auth**: `sigv4`
- **Signature**: `def get_transformer(x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTransformerErrorBody]`
- **Error**: `GetTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTransformerOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_get_transformer.py` |
| `GetTransformerErrorBody` | `amazon_b2b_data_interchange/errors/get_transformer_error.py` |

### client.transformers.get_transformer_job

- **Route**: `POST /#GetTransformerJob`
- **Auth**: `sigv4`
- **Signature**: `def get_transformer_job(x_amz_target: XAmzTargetGetTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTransformerJobErrorBody]`
- **Error**: `GetTransformerJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTransformerJobOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_get_transformer_job.py` |
| `GetTransformerJobErrorBody` | `amazon_b2b_data_interchange/errors/get_transformer_job_error.py` |

### client.transformers.list_transformers

- **Route**: `POST /#ListTransformers`
- **Auth**: `sigv4`
- **Signature**: `def list_transformers(x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTransformersErrorBody]`
- **Error**: `ListTransformersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTransformersOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_list_transformers.py` |
| `ListTransformersErrorBody` | `amazon_b2b_data_interchange/errors/list_transformers_error.py` |

### client.transformers.start_transformer_job

- **Route**: `POST /#StartTransformerJob`
- **Auth**: `sigv4`
- **Signature**: `def start_transformer_job(x_amz_target: XAmzTargetStartTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartTransformerJobErrorBody]`
- **Error**: `StartTransformerJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartTransformerJobOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_start_transformer_job.py` |
| `StartTransformerJobErrorBody` | `amazon_b2b_data_interchange/errors/start_transformer_job_error.py` |

### client.transformers.update_transformer

- **Route**: `POST /#UpdateTransformer`
- **Auth**: `sigv4`
- **Signature**: `def update_transformer(x_amz_target: XAmzTargetUpdateTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTransformerErrorBody]`
- **Error**: `UpdateTransformerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTransformerOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_update_transformer.py` |
| `UpdateTransformerErrorBody` | `amazon_b2b_data_interchange/errors/update_transformer_error.py` |

