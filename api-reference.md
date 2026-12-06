# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonB2BDataInterchangeClient](amazon_b2b_data_interchange/client.py)

## Capabilities

> Source: [Capabilities](amazon_b2b_data_interchange/apis/capabilities.py)

<details>
<summary><code>def create_capability(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capabilities.create_capability(XAmzTarget.B2_BI_CREATE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCapabilityErrorBody
```

**Async**

```python
try:
    await async_client.capabilities.create_capability(XAmzTarget.B2_BI_CREATE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCapabilityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[CreateCapabilityErrorBody](amazon_b2b_data_interchange/errors/create_capability_error.py)&#93;</code>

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
<summary><code>def delete_capability(x_amz_target: XAmzTargetDeleteCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capabilities.delete_capability(XAmzTargetDeleteCapability.B2_BI_DELETE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCapabilityErrorBody
```

**Async**

```python
try:
    await async_client.capabilities.delete_capability(XAmzTargetDeleteCapability.B2_BI_DELETE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCapabilityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[DeleteCapabilityErrorBody](amazon_b2b_data_interchange/errors/delete_capability_error.py)&#93;</code>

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
<summary><code>def get_capability(x_amz_target: XAmzTargetGetCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capabilities.get_capability(XAmzTargetGetCapability.B2_BI_GET_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapabilityErrorBody
```

**Async**

```python
try:
    await async_client.capabilities.get_capability(XAmzTargetGetCapability.B2_BI_GET_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCapabilityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GetCapabilityErrorBody](amazon_b2b_data_interchange/errors/get_capability_error.py)&#93;</code>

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
<summary><code>def list_capabilities(x_amz_target: XAmzTargetListCapabilitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capabilities.list_capabilities(XAmzTargetListCapabilities.B2_BI_LIST_CAPABILITIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCapabilitiesErrorBody
```

**Async**

```python
try:
    await async_client.capabilities.list_capabilities(XAmzTargetListCapabilities.B2_BI_LIST_CAPABILITIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCapabilitiesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[ListCapabilitiesErrorBody](amazon_b2b_data_interchange/errors/list_capabilities_error.py)&#93;</code>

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
<summary><code>def update_capability(x_amz_target: XAmzTargetUpdateCapabilityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.capabilities.update_capability(XAmzTargetUpdateCapability.B2_BI_UPDATE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCapabilityErrorBody
```

**Async**

```python
try:
    await async_client.capabilities.update_capability(XAmzTargetUpdateCapability.B2_BI_UPDATE_CAPABILITY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCapabilityErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[UpdateCapabilityErrorBody](amazon_b2b_data_interchange/errors/update_capability_error.py)&#93;</code>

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
<summary><code>def create_partnership(x_amz_target: XAmzTargetAwsB2BDataInterchangePartnershipsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partnerships.create_partnership(XAmzTargetAwsB2BDataInterchangePartnershipsApi.B2_BI_CREATE_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePartnershipErrorBody
```

**Async**

```python
try:
    await async_client.partnerships.create_partnership(
        XAmzTargetAwsB2BDataInterchangePartnershipsApi.B2_BI_CREATE_PARTNERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePartnershipErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[CreatePartnershipErrorBody](amazon_b2b_data_interchange/errors/create_partnership_error.py)&#93;</code>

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
<summary><code>def delete_partnership(x_amz_target: XAmzTargetDeletePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partnerships.delete_partnership(XAmzTargetDeletePartnership.B2_BI_DELETE_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePartnershipErrorBody
```

**Async**

```python
try:
    await async_client.partnerships.delete_partnership(XAmzTargetDeletePartnership.B2_BI_DELETE_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePartnershipErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[DeletePartnershipErrorBody](amazon_b2b_data_interchange/errors/delete_partnership_error.py)&#93;</code>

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
<summary><code>def get_partnership(x_amz_target: XAmzTargetGetPartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partnerships.get_partnership(XAmzTargetGetPartnership.B2_BI_GET_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPartnershipErrorBody
```

**Async**

```python
try:
    await async_client.partnerships.get_partnership(XAmzTargetGetPartnership.B2_BI_GET_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPartnershipErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GetPartnershipErrorBody](amazon_b2b_data_interchange/errors/get_partnership_error.py)&#93;</code>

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
<summary><code>def list_partnerships(x_amz_target: XAmzTargetListPartnershipsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partnerships.list_partnerships(XAmzTargetListPartnerships.B2_BI_LIST_PARTNERSHIPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnershipsErrorBody
```

**Async**

```python
try:
    await async_client.partnerships.list_partnerships(XAmzTargetListPartnerships.B2_BI_LIST_PARTNERSHIPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPartnershipsErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[ListPartnershipsErrorBody](amazon_b2b_data_interchange/errors/list_partnerships_error.py)&#93;</code>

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
<summary><code>def update_partnership(x_amz_target: XAmzTargetUpdatePartnershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.partnerships.update_partnership(XAmzTargetUpdatePartnership.B2_BI_UPDATE_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePartnershipErrorBody
```

**Async**

```python
try:
    await async_client.partnerships.update_partnership(XAmzTargetUpdatePartnership.B2_BI_UPDATE_PARTNERSHIP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePartnershipErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[UpdatePartnershipErrorBody](amazon_b2b_data_interchange/errors/update_partnership_error.py)&#93;</code>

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
<summary><code>def create_profile(x_amz_target: XAmzTargetAwsB2BDataInterchangeProfilesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.profiles.create_profile(XAmzTargetAwsB2BDataInterchangeProfilesApi.B2_BI_CREATE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProfileErrorBody
```

**Async**

```python
try:
    await async_client.profiles.create_profile(XAmzTargetAwsB2BDataInterchangeProfilesApi.B2_BI_CREATE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[CreateProfileErrorBody](amazon_b2b_data_interchange/errors/create_profile_error.py)&#93;</code>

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
<summary><code>def delete_profile(x_amz_target: XAmzTargetDeleteProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.profiles.delete_profile(XAmzTargetDeleteProfile.B2_BI_DELETE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProfileErrorBody
```

**Async**

```python
try:
    await async_client.profiles.delete_profile(XAmzTargetDeleteProfile.B2_BI_DELETE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[DeleteProfileErrorBody](amazon_b2b_data_interchange/errors/delete_profile_error.py)&#93;</code>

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
<summary><code>def get_profile(x_amz_target: XAmzTargetGetProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.profiles.get_profile(XAmzTargetGetProfile.B2_BI_GET_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProfileErrorBody
```

**Async**

```python
try:
    await async_client.profiles.get_profile(XAmzTargetGetProfile.B2_BI_GET_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GetProfileErrorBody](amazon_b2b_data_interchange/errors/get_profile_error.py)&#93;</code>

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
<summary><code>def list_profiles(x_amz_target: XAmzTargetListProfilesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.profiles.list_profiles(XAmzTargetListProfiles.B2_BI_LIST_PROFILES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProfilesErrorBody
```

**Async**

```python
try:
    await async_client.profiles.list_profiles(XAmzTargetListProfiles.B2_BI_LIST_PROFILES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListProfilesErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[ListProfilesErrorBody](amazon_b2b_data_interchange/errors/list_profiles_error.py)&#93;</code>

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
<summary><code>def update_profile(x_amz_target: XAmzTargetUpdateProfileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.profiles.update_profile(XAmzTargetUpdateProfile.B2_BI_UPDATE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProfileErrorBody
```

**Async**

```python
try:
    await async_client.profiles.update_profile(XAmzTargetUpdateProfile.B2_BI_UPDATE_PROFILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateProfileErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[UpdateProfileErrorBody](amazon_b2b_data_interchange/errors/update_profile_error.py)&#93;</code>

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
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAwsB2BDataInterchangeTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.list_tags_for_resource(XAmzTargetAwsB2BDataInterchangeTagsApi.B2_BI_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.list_tags_for_resource(XAmzTargetAwsB2BDataInterchangeTagsApi.B2_BI_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_b2b_data_interchange/errors/list_tags_for_resource_error.py)&#93;</code>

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
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.tag_resource(XAmzTargetTagResource.B2_BI_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.tag_resource(XAmzTargetTagResource.B2_BI_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_b2b_data_interchange/errors/tag_resource_error.py)&#93;</code>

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
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.tags.untag_resource(XAmzTargetUntagResource.B2_BI_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tags.untag_resource(XAmzTargetUntagResource.B2_BI_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_b2b_data_interchange/errors/untag_resource_error.py)&#93;</code>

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
<summary><code>def create_starter_mapping_template(x_amz_target: XAmzTargetAwsB2BDataInterchangeTestingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.testing.create_starter_mapping_template(
        XAmzTargetAwsB2BDataInterchangeTestingApi.B2_BI_CREATE_STARTER_MAPPING_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStarterMappingTemplateErrorBody
```

**Async**

```python
try:
    await async_client.testing.create_starter_mapping_template(
        XAmzTargetAwsB2BDataInterchangeTestingApi.B2_BI_CREATE_STARTER_MAPPING_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStarterMappingTemplateErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[CreateStarterMappingTemplateErrorBody](amazon_b2b_data_interchange/errors/create_starter_mapping_template_error.py)&#93;</code>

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
<summary><code>def generate_mapping(x_amz_target: XAmzTargetGenerateMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.testing.generate_mapping(XAmzTargetGenerateMapping.B2_BI_GENERATE_MAPPING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateMappingErrorBody
```

**Async**

```python
try:
    await async_client.testing.generate_mapping(XAmzTargetGenerateMapping.B2_BI_GENERATE_MAPPING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GenerateMappingErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GenerateMappingErrorBody](amazon_b2b_data_interchange/errors/generate_mapping_error.py)&#93;</code>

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
<summary><code>def test_conversion(x_amz_target: XAmzTargetTestConversionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.testing.test_conversion(XAmzTargetTestConversion.B2_BI_TEST_CONVERSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestConversionErrorBody
```

**Async**

```python
try:
    await async_client.testing.test_conversion(XAmzTargetTestConversion.B2_BI_TEST_CONVERSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestConversionErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[TestConversionErrorBody](amazon_b2b_data_interchange/errors/test_conversion_error.py)&#93;</code>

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
<summary><code>def test_mapping(x_amz_target: XAmzTargetTestMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.testing.test_mapping(XAmzTargetTestMapping.B2_BI_TEST_MAPPING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestMappingErrorBody
```

**Async**

```python
try:
    await async_client.testing.test_mapping(XAmzTargetTestMapping.B2_BI_TEST_MAPPING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestMappingErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[TestMappingErrorBody](amazon_b2b_data_interchange/errors/test_mapping_error.py)&#93;</code>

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
<summary><code>def test_parsing(x_amz_target: XAmzTargetTestParsingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.testing.test_parsing(XAmzTargetTestParsing.B2_BI_TEST_PARSING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestParsingErrorBody
```

**Async**

```python
try:
    await async_client.testing.test_parsing(XAmzTargetTestParsing.B2_BI_TEST_PARSING)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestParsingErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[TestParsingErrorBody](amazon_b2b_data_interchange/errors/test_parsing_error.py)&#93;</code>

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
<summary><code>def create_transformer(x_amz_target: XAmzTargetAwsB2BDataInterchangeTransformersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.create_transformer(XAmzTargetAwsB2BDataInterchangeTransformersApi.B2_BI_CREATE_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransformerErrorBody
```

**Async**

```python
try:
    await async_client.transformers.create_transformer(
        XAmzTargetAwsB2BDataInterchangeTransformersApi.B2_BI_CREATE_TRANSFORMER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTransformerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[CreateTransformerErrorBody](amazon_b2b_data_interchange/errors/create_transformer_error.py)&#93;</code>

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
<summary><code>def delete_transformer(x_amz_target: XAmzTargetDeleteTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.delete_transformer(XAmzTargetDeleteTransformer.B2_BI_DELETE_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTransformerErrorBody
```

**Async**

```python
try:
    await async_client.transformers.delete_transformer(XAmzTargetDeleteTransformer.B2_BI_DELETE_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTransformerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[DeleteTransformerErrorBody](amazon_b2b_data_interchange/errors/delete_transformer_error.py)&#93;</code>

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
<summary><code>def get_transformer(x_amz_target: XAmzTargetGetTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.get_transformer(XAmzTargetGetTransformer.B2_BI_GET_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransformerErrorBody
```

**Async**

```python
try:
    await async_client.transformers.get_transformer(XAmzTargetGetTransformer.B2_BI_GET_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransformerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GetTransformerErrorBody](amazon_b2b_data_interchange/errors/get_transformer_error.py)&#93;</code>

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
<summary><code>def get_transformer_job(x_amz_target: XAmzTargetGetTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.get_transformer_job(XAmzTargetGetTransformerJob.B2_BI_GET_TRANSFORMER_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransformerJobErrorBody
```

**Async**

```python
try:
    await async_client.transformers.get_transformer_job(XAmzTargetGetTransformerJob.B2_BI_GET_TRANSFORMER_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTransformerJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[GetTransformerJobErrorBody](amazon_b2b_data_interchange/errors/get_transformer_job_error.py)&#93;</code>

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
<summary><code>def list_transformers(x_amz_target: XAmzTargetListTransformersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.list_transformers(XAmzTargetListTransformers.B2_BI_LIST_TRANSFORMERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTransformersErrorBody
```

**Async**

```python
try:
    await async_client.transformers.list_transformers(XAmzTargetListTransformers.B2_BI_LIST_TRANSFORMERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTransformersErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[ListTransformersErrorBody](amazon_b2b_data_interchange/errors/list_transformers_error.py)&#93;</code>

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
<summary><code>def start_transformer_job(x_amz_target: XAmzTargetStartTransformerJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.start_transformer_job(XAmzTargetStartTransformerJob.B2_BI_START_TRANSFORMER_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTransformerJobErrorBody
```

**Async**

```python
try:
    await async_client.transformers.start_transformer_job(XAmzTargetStartTransformerJob.B2_BI_START_TRANSFORMER_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartTransformerJobErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[StartTransformerJobErrorBody](amazon_b2b_data_interchange/errors/start_transformer_job_error.py)&#93;</code>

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
<summary><code>def update_transformer(x_amz_target: XAmzTargetUpdateTransformerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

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
try:
    client.transformers.update_transformer(XAmzTargetUpdateTransformer.B2_BI_UPDATE_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTransformerErrorBody
```

**Async**

```python
try:
    await async_client.transformers.update_transformer(XAmzTargetUpdateTransformer.B2_BI_UPDATE_TRANSFORMER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTransformerErrorBody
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

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_b2b_data_interchange/core/exceptions.py)&#91;[UpdateTransformerErrorBody](amazon_b2b_data_interchange/errors/update_transformer_error.py)&#93;</code>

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

