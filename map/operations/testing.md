<!-- Generated file — do not edit; regenerated with the SDK. -->

# Testing — operations

Accessor: `client.testing` · Source: `amazon_b2b_data_interchange/apis/testing.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.testing.create_starter_mapping_template

- **Route**: `POST /#CreateStarterMappingTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_starter_mapping_template(x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStarterMappingTemplateErrorBody]`
- **Error**: `CreateStarterMappingTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsB2BDataInterchangeTestingApiOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_testing_api.py` |
| `CreateStarterMappingTemplateErrorBody` | `amazon_b2b_data_interchange/errors/create_starter_mapping_template_error.py` |

### client.testing.generate_mapping

- **Route**: `POST /#GenerateMapping`
- **Auth**: `sigv4`
- **Signature**: `def generate_mapping(x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateMappingErrorBody]`
- **Error**: `GenerateMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGenerateMappingOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_generate_mapping.py` |
| `GenerateMappingErrorBody` | `amazon_b2b_data_interchange/errors/generate_mapping_error.py` |

### client.testing.test_conversion

- **Route**: `POST /#TestConversion`
- **Auth**: `sigv4`
- **Signature**: `def test_conversion(x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestConversionErrorBody]`
- **Error**: `TestConversionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestConversionOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_test_conversion.py` |
| `TestConversionErrorBody` | `amazon_b2b_data_interchange/errors/test_conversion_error.py` |

### client.testing.test_mapping

- **Route**: `POST /#TestMapping`
- **Auth**: `sigv4`
- **Signature**: `def test_mapping(x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestMappingErrorBody]`
- **Error**: `TestMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestMappingOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_test_mapping.py` |
| `TestMappingErrorBody` | `amazon_b2b_data_interchange/errors/test_mapping_error.py` |

### client.testing.test_parsing

- **Route**: `POST /#TestParsing`
- **Auth**: `sigv4`
- **Signature**: `def test_parsing(x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestParsingErrorBody]`
- **Error**: `TestParsingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestParsingOrStr` | `amazon_b2b_data_interchange/models/enums/x_amz_target_test_parsing.py` |
| `TestParsingErrorBody` | `amazon_b2b_data_interchange/errors/test_parsing_error.py` |

