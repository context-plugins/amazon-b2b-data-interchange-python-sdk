# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonB2BDataInterchangeClient](amazon_b2b_data_interchange/client.py)

## Capabilities

> Source: [Capabilities](amazon_b2b_data_interchange/apis/capabilities.py)

<details>
<summary><code>def create_capability(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Instantiates a capability based on the specified parameters. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capabilities.with_raw_response.create_capability(XAmzTarget.B2_BI_CREATE_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapabilityErrorBody
```

**Async**

```python
result = await async_client.capabilities.with_raw_response.create_capability(XAmzTarget.B2_BI_CREATE_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [CreateCapabilityErrorBody](amazon_b2b_data_interchange/errors/create_capability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateCapabilityErrorBody](amazon_b2b_data_interchange/errors/create_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_capability(x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified capability. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capabilities.with_raw_response.delete_capability(XAmzTargetDeleteCapability.B2_BI_DELETE_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapabilityErrorBody
```

**Async**

```python
result = await async_client.capabilities.with_raw_response.delete_capability(
    XAmzTargetDeleteCapability.B2_BI_DELETE_CAPABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCapabilityOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_delete_capability.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [DeleteCapabilityErrorBody](amazon_b2b_data_interchange/errors/delete_capability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteCapabilityErrorBody](amazon_b2b_data_interchange/errors/delete_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_capability(x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details for the specified capability. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capabilities.with_raw_response.get_capability(XAmzTargetGetCapability.B2_BI_GET_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapabilityErrorBody
```

**Async**

```python
result = await async_client.capabilities.with_raw_response.get_capability(XAmzTargetGetCapability.B2_BI_GET_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCapabilityOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_get_capability.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GetCapabilityErrorBody](amazon_b2b_data_interchange/errors/get_capability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCapabilityErrorBody](amazon_b2b_data_interchange/errors/get_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_capabilities(x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListCapabilitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the capabilities associated with your Amazon Web Services account for your current or specified region. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capabilities.with_raw_response.list_capabilities(XAmzTargetListCapabilities.B2_BI_LIST_CAPABILITIES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCapabilitiesErrorBody
```

**Async**

```python
result = await async_client.capabilities.with_raw_response.list_capabilities(
    XAmzTargetListCapabilities.B2_BI_LIST_CAPABILITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCapabilitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCapabilitiesOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_list_capabilities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [ListCapabilitiesErrorBody](amazon_b2b_data_interchange/errors/list_capabilities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListCapabilitiesErrorBody](amazon_b2b_data_interchange/errors/list_capabilities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_capability(x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateCapabilityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates some of the parameters for a capability, based on the specified parameters. A trading capability contains the information required to transform incoming EDI documents into JSON or XML outputs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.capabilities.with_raw_response.update_capability(XAmzTargetUpdateCapability.B2_BI_UPDATE_CAPABILITY)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapabilityErrorBody
```

**Async**

```python
result = await async_client.capabilities.with_raw_response.update_capability(
    XAmzTargetUpdateCapability.B2_BI_UPDATE_CAPABILITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCapabilityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCapabilityOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_update_capability.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [UpdateCapabilityErrorBody](amazon_b2b_data_interchange/errors/update_capability_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateCapabilityErrorBody](amazon_b2b_data_interchange/errors/update_capability_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Partnerships

> Source: [Partnerships](amazon_b2b_data_interchange/apis/partnerships.py)

<details>
<summary><code>def create_partnership(x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreatePartnershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a partnership between a customer and a trading partner, based on the supplied parameters. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partnerships.with_raw_response.create_partnership(
    XAmzTargetAwsB2BDataInterchangePartnershipsApi.B2_BI_CREATE_PARTNERSHIP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnershipErrorBody
```

**Async**

```python
result = await async_client.partnerships.with_raw_response.create_partnership(
    XAmzTargetAwsB2BDataInterchangePartnershipsApi.B2_BI_CREATE_PARTNERSHIP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePartnershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_partnerships_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [CreatePartnershipErrorBody](amazon_b2b_data_interchange/errors/create_partnership_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreatePartnershipErrorBody](amazon_b2b_data_interchange/errors/create_partnership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_partnership(x_amz_target: XAmzTargetDeletePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeletePartnershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified partnership. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partnerships.with_raw_response.delete_partnership(XAmzTargetDeletePartnership.B2_BI_DELETE_PARTNERSHIP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnershipErrorBody
```

**Async**

```python
result = await async_client.partnerships.with_raw_response.delete_partnership(
    XAmzTargetDeletePartnership.B2_BI_DELETE_PARTNERSHIP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePartnershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePartnershipOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_delete_partnership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [DeletePartnershipErrorBody](amazon_b2b_data_interchange/errors/delete_partnership_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeletePartnershipErrorBody](amazon_b2b_data_interchange/errors/delete_partnership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_partnership(x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPartnershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details for a partnership, based on the partner and profile IDs specified. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partnerships.with_raw_response.get_partnership(XAmzTargetGetPartnership.B2_BI_GET_PARTNERSHIP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPartnershipErrorBody
```

**Async**

```python
result = await async_client.partnerships.with_raw_response.get_partnership(
    XAmzTargetGetPartnership.B2_BI_GET_PARTNERSHIP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPartnershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPartnershipOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_get_partnership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GetPartnershipErrorBody](amazon_b2b_data_interchange/errors/get_partnership_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPartnershipErrorBody](amazon_b2b_data_interchange/errors/get_partnership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_partnerships(x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListPartnershipsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the partnerships associated with your Amazon Web Services account for your current or specified region. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partnerships.with_raw_response.list_partnerships(XAmzTargetListPartnerships.B2_BI_LIST_PARTNERSHIPS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnershipsErrorBody
```

**Async**

```python
result = await async_client.partnerships.with_raw_response.list_partnerships(
    XAmzTargetListPartnerships.B2_BI_LIST_PARTNERSHIPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPartnershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPartnershipsOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_list_partnerships.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [ListPartnershipsErrorBody](amazon_b2b_data_interchange/errors/list_partnerships_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListPartnershipsErrorBody](amazon_b2b_data_interchange/errors/list_partnerships_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_partnership(x_amz_target: XAmzTargetUpdatePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdatePartnershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates some of the parameters for a partnership between a customer and trading partner. A partnership represents the connection between you and your trading partner. It ties together a profile and one or more trading capabilities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.partnerships.with_raw_response.update_partnership(XAmzTargetUpdatePartnership.B2_BI_UPDATE_PARTNERSHIP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePartnershipErrorBody
```

**Async**

```python
result = await async_client.partnerships.with_raw_response.update_partnership(
    XAmzTargetUpdatePartnership.B2_BI_UPDATE_PARTNERSHIP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePartnershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePartnershipOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_update_partnership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [UpdatePartnershipErrorBody](amazon_b2b_data_interchange/errors/update_partnership_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdatePartnershipErrorBody](amazon_b2b_data_interchange/errors/update_partnership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Profiles

> Source: [Profiles](amazon_b2b_data_interchange/apis/profiles.py)

<details>
<summary><code>def create_profile(x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a customer profile. You can have up to five customer profiles, each representing a distinct private network. A profile is the mechanism used to create the concept of a private network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.create_profile(
    XAmzTargetAwsB2BDataInterchangeProfilesApi.B2_BI_CREATE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfileErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.create_profile(
    XAmzTargetAwsB2BDataInterchangeProfilesApi.B2_BI_CREATE_PROFILE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_profiles_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [CreateProfileErrorBody](amazon_b2b_data_interchange/errors/create_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateProfileErrorBody](amazon_b2b_data_interchange/errors/create_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_profile(x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified profile. A profile is the mechanism used to create the concept of a private network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.delete_profile(XAmzTargetDeleteProfile.B2_BI_DELETE_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfileErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.delete_profile(XAmzTargetDeleteProfile.B2_BI_DELETE_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteProfileOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_delete_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [DeleteProfileErrorBody](amazon_b2b_data_interchange/errors/delete_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteProfileErrorBody](amazon_b2b_data_interchange/errors/delete_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details for the profile specified by the profile ID. A profile is the mechanism used to create the concept of a private network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.get_profile(XAmzTargetGetProfile.B2_BI_GET_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.get_profile(XAmzTargetGetProfile.B2_BI_GET_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProfileOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_get_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GetProfileErrorBody](amazon_b2b_data_interchange/errors/get_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProfileErrorBody](amazon_b2b_data_interchange/errors/get_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_profiles(x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the profiles associated with your Amazon Web Services account for your current or specified region. A profile is the mechanism used to create the concept of a private network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.list_profiles(XAmzTargetListProfiles.B2_BI_LIST_PROFILES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilesErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.list_profiles(XAmzTargetListProfiles.B2_BI_LIST_PROFILES)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListProfilesOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_list_profiles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [ListProfilesErrorBody](amazon_b2b_data_interchange/errors/list_profiles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListProfilesErrorBody](amazon_b2b_data_interchange/errors/list_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_profile(x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified parameters for a profile. A profile is the mechanism used to create the concept of a private network.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.profiles.with_raw_response.update_profile(XAmzTargetUpdateProfile.B2_BI_UPDATE_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfileErrorBody
```

**Async**

```python
result = await async_client.profiles.with_raw_response.update_profile(XAmzTargetUpdateProfile.B2_BI_UPDATE_PROFILE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProfileOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_update_profile.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [UpdateProfileErrorBody](amazon_b2b_data_interchange/errors/update_profile_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProfileErrorBody](amazon_b2b_data_interchange/errors/update_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_b2b_data_interchange/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAwsB2BDataInterchangeTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. The resource can be a capability, partnership, profile, or transformer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAwsB2BDataInterchangeTagsApi.B2_BI_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource(
    XAmzTargetAwsB2BDataInterchangeTagsApi.B2_BI_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsB2BDataInterchangeTagsApiOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_b2b_data_interchange/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_b2b_data_interchange/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). Resources are capability, partnership, profile, transformers and other entities. There is no response returned from this call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource(XAmzTargetTagResource.B2_BI_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource(XAmzTargetTagResource.B2_BI_TAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [TagResourceErrorBody](amazon_b2b_data_interchange/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_b2b_data_interchange/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches a key-value pair from the specified resource, as identified by its Amazon Resource Name (ARN). Resources are capability, partnership, profile, transformers and other entities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource(XAmzTargetUntagResource.B2_BI_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource(XAmzTargetUntagResource.B2_BI_UNTAG_RESOURCE)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_b2b_data_interchange/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_b2b_data_interchange/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Testing

> Source: [Testing](amazon_b2b_data_interchange/apis/testing.py)

<details>
<summary><code>def create_starter_mapping_template(x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateStarterMappingTemplateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Amazon Web Services B2B Data Interchange uses a mapping template in JSONata or XSLT format to transform a customer input file into a JSON or XML file that can be converted to EDI. If you provide a sample EDI file with the same structure as the EDI files that you wish to generate, then the service can generate a mapping template. The starter template contains placeholder values which you can replace with JSONata or XSLT expressions to take data from your input file and insert it into the JSON or XML file that is used to generate the EDI. If you do not provide a sample EDI file, then the service can generate a mapping template based on the EDI settings in the templateDetails parameter. Currently, we only support generating a template that can generate the input to produce an Outbound X12 EDI file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.testing.with_raw_response.create_starter_mapping_template(
    XAmzTargetAwsB2BDataInterchangeTestingApi.B2_BI_CREATE_STARTER_MAPPING_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStarterMappingTemplateErrorBody
```

**Async**

```python
result = await async_client.testing.with_raw_response.create_starter_mapping_template(
    XAmzTargetAwsB2BDataInterchangeTestingApi.B2_BI_CREATE_STARTER_MAPPING_TEMPLATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateStarterMappingTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsB2BDataInterchangeTestingApiOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_testing_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [CreateStarterMappingTemplateErrorBody](amazon_b2b_data_interchange/errors/create_starter_mapping_template_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateStarterMappingTemplateErrorBody](amazon_b2b_data_interchange/errors/create_starter_mapping_template_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def generate_mapping(x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GenerateMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Takes sample input and output documents and uses Amazon Bedrock to generate a mapping automatically. Depending on the accuracy and other factors, you can then edit the mapping for your needs. Before you can use the AI-assisted feature for Amazon Web Services B2B Data Interchange you must enable models in Amazon Bedrock. For details, see AI-assisted template mapping prerequisites in the Amazon Web Services B2B Data Interchange User guide. To generate a mapping, perform the following steps: Start with an X12 EDI document to use as the input. Call TestMapping using your EDI document. Use the output from the TestMapping operation as either input or output for your GenerateMapping call, along with your sample file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.testing.with_raw_response.generate_mapping(XAmzTargetGenerateMapping.B2_BI_GENERATE_MAPPING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateMappingErrorBody
```

**Async**

```python
result = await async_client.testing.with_raw_response.generate_mapping(XAmzTargetGenerateMapping.B2_BI_GENERATE_MAPPING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGenerateMappingOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_generate_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GenerateMappingErrorBody](amazon_b2b_data_interchange/errors/generate_mapping_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GenerateMappingErrorBody](amazon_b2b_data_interchange/errors/generate_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_conversion(x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestConversionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This operation mimics the latter half of a typical Outbound EDI request. It takes an input JSON/XML in the B2Bi shape as input, converts it to an X12 EDI string, and return that string.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.testing.with_raw_response.test_conversion(XAmzTargetTestConversion.B2_BI_TEST_CONVERSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestConversionErrorBody
```

**Async**

```python
result = await async_client.testing.with_raw_response.test_conversion(XAmzTargetTestConversion.B2_BI_TEST_CONVERSION)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestConversionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestConversionOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_test_conversion.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [TestConversionErrorBody](amazon_b2b_data_interchange/errors/test_conversion_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestConversionErrorBody](amazon_b2b_data_interchange/errors/test_conversion_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_mapping(x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestMappingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Maps the input file according to the provided template file. The API call downloads the file contents from the Amazon S3 location, and passes the contents in as a string, to the inputFileContent parameter.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.testing.with_raw_response.test_mapping(XAmzTargetTestMapping.B2_BI_TEST_MAPPING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMappingErrorBody
```

**Async**

```python
result = await async_client.testing.with_raw_response.test_mapping(XAmzTargetTestMapping.B2_BI_TEST_MAPPING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestMappingOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_test_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [TestMappingErrorBody](amazon_b2b_data_interchange/errors/test_mapping_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestMappingErrorBody](amazon_b2b_data_interchange/errors/test_mapping_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_parsing(x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TestParsingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Parses the input EDI (electronic data interchange) file. The input file has a file size limit of 250 KB.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.testing.with_raw_response.test_parsing(XAmzTargetTestParsing.B2_BI_TEST_PARSING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestParsingErrorBody
```

**Async**

```python
result = await async_client.testing.with_raw_response.test_parsing(XAmzTargetTestParsing.B2_BI_TEST_PARSING)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestParsingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestParsingOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_test_parsing.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [TestParsingErrorBody](amazon_b2b_data_interchange/errors/test_parsing_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TestParsingErrorBody](amazon_b2b_data_interchange/errors/test_parsing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Transformers

> Source: [Transformers](amazon_b2b_data_interchange/apis/transformers.py)

<details>
<summary><code>def create_transformer(x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a transformer. Amazon Web Services B2B Data Interchange currently supports two scenarios: Inbound EDI: the Amazon Web Services customer receives an EDI file from their trading partner. Amazon Web Services B2B Data Interchange converts this EDI file into a JSON or XML file with a service-defined structure. A mapping template provided by the customer, in JSONata or XSLT format, is optionally applied to this file to produce a JSON or XML file with the structure the customer requires. Outbound EDI: the Amazon Web Services customer has a JSON or XML file containing data that they wish to use in an EDI file. A mapping template, provided by the customer (in either JSONata or XSLT format) is applied to this file to generate a JSON or XML file in the service-defined structure. This file is then converted to an EDI file. The following fields are provided for backwards compatibility only: fileFormat, mappingTemplate, ediType, and sampleDocument. Use the mapping data type in place of mappingTemplate and fileFormat Use the sampleDocuments data type in place of sampleDocument Use either the inputConversion or outputConversion in place of ediType

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.create_transformer(
    XAmzTargetAwsB2BDataInterchangeTransformersApi.B2_BI_CREATE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransformerErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.create_transformer(
    XAmzTargetAwsB2BDataInterchangeTransformersApi.B2_BI_CREATE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_aws_b2_b_data_interchange_transformers_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [CreateTransformerErrorBody](amazon_b2b_data_interchange/errors/create_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTransformerErrorBody](amazon_b2b_data_interchange/errors/create_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_transformer(x_amz_target: XAmzTargetDeleteTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified transformer. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.delete_transformer(XAmzTargetDeleteTransformer.B2_BI_DELETE_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTransformerErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.delete_transformer(
    XAmzTargetDeleteTransformer.B2_BI_DELETE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTransformerOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_delete_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [DeleteTransformerErrorBody](amazon_b2b_data_interchange/errors/delete_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTransformerErrorBody](amazon_b2b_data_interchange/errors/delete_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transformer(x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details for the transformer specified by the transformer ID. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.get_transformer(XAmzTargetGetTransformer.B2_BI_GET_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.get_transformer(
    XAmzTargetGetTransformer.B2_BI_GET_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTransformerOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_get_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GetTransformerErrorBody](amazon_b2b_data_interchange/errors/get_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTransformerErrorBody](amazon_b2b_data_interchange/errors/get_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_transformer_job(x_amz_target: XAmzTargetGetTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTransformerJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of the transformer run, based on the Transformer job ID. If 30 days have elapsed since your transformer job was started, the system deletes it. So, if you run GetTransformerJob and supply a transformerId and transformerJobId for a job that was started more than 30 days previously, you receive a 404 response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.get_transformer_job(
    XAmzTargetGetTransformerJob.B2_BI_GET_TRANSFORMER_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerJobErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.get_transformer_job(
    XAmzTargetGetTransformerJob.B2_BI_GET_TRANSFORMER_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTransformerJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTransformerJobOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_get_transformer_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [GetTransformerJobErrorBody](amazon_b2b_data_interchange/errors/get_transformer_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTransformerJobErrorBody](amazon_b2b_data_interchange/errors/get_transformer_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_transformers(x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTransformersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the available transformers. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.list_transformers(XAmzTargetListTransformers.B2_BI_LIST_TRANSFORMERS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTransformersErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.list_transformers(
    XAmzTargetListTransformers.B2_BI_LIST_TRANSFORMERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTransformersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTransformersOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_list_transformers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [ListTransformersErrorBody](amazon_b2b_data_interchange/errors/list_transformers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTransformersErrorBody](amazon_b2b_data_interchange/errors/list_transformers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_transformer_job(x_amz_target: XAmzTargetStartTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartTransformerJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Runs a job, using a transformer, to parse input EDI (electronic data interchange) file into the output structures used by Amazon Web Services B2B Data Interchange. If you only want to transform EDI (electronic data interchange) documents, you don't need to create profiles, partnerships or capabilities. Just create and configure a transformer, and then run the StartTransformerJob API to process your files. The system stores transformer jobs for 30 days. During that period, you can run GetTransformerJob and supply its transformerId and transformerJobId to return details of the job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.start_transformer_job(
    XAmzTargetStartTransformerJob.B2_BI_START_TRANSFORMER_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTransformerJobErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.start_transformer_job(
    XAmzTargetStartTransformerJob.B2_BI_START_TRANSFORMER_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartTransformerJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartTransformerJobOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_start_transformer_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [StartTransformerJobErrorBody](amazon_b2b_data_interchange/errors/start_transformer_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartTransformerJobErrorBody](amazon_b2b_data_interchange/errors/start_transformer_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_transformer(x_amz_target: XAmzTargetUpdateTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTransformerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified parameters for a transformer. A transformer can take an EDI file as input and transform it into a JSON-or XML-formatted document. Alternatively, a transformer can take a JSON-or XML-formatted document as input and transform it into an EDI file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.transformers.with_raw_response.update_transformer(XAmzTargetUpdateTransformer.B2_BI_UPDATE_TRANSFORMER)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTransformerErrorBody
```

**Async**

```python
result = await async_client.transformers.with_raw_response.update_transformer(
    XAmzTargetUpdateTransformer.B2_BI_UPDATE_TRANSFORMER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTransformerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTransformerOrStr](amazon_b2b_data_interchange/models/enums/x_amz_target_update_transformer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_b2b_data_interchange/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_b2b_data_interchange/core/results.py)&#91;None, [UpdateTransformerErrorBody](amazon_b2b_data_interchange/errors/update_transformer_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTransformerErrorBody](amazon_b2b_data_interchange/errors/update_transformer_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_b2b_data_interchange/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

