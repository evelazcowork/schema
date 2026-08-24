# ISE Endpoint Configuration

_Source: https://netascode.cisco.com/docs/data_models/ise/identity_management/endpoint/_
_Fetched: 2026-08-18_

## Overview

Location: `Work Centers` → `Network Access` → `Identities` → `Endpoints`

Manages endpoint device registrations within Cisco ISE for MAC address-based device identification and grouping.

## Data Model Structure

### Class: `endpoints`

| Attribute | Type | Required | Constraint | Default |
|-----------|------|----------|-----------|---------|
| `mac` | String | **Yes** | Regex: `^([0-9A-Fa-f]{2}:){5}([0-9A-Fa-f]{2})$` | — |
| `description` | String | No | — | — |
| `identity_store` | String | No | — | — |
| `identity_store_id` | String | No | — | — |
| `endpoint_identity_group` | String | No | — | — |
| `static_profile_assignment` | Boolean | **Yes** | true/false | — |
| `static_profile_assignment_defined` | Boolean | No | true/false | — |
| `static_group_assignment` | Boolean | **Yes** | true/false | — |
| `static_group_assignment_defined` | Boolean | No | true/false | — |
| `portal_user` | String | No | — | — |
| `profile_name` | String | No | Resolved to profile ID automatically | — |
| `profile_id` | String | No | Direct profile identifier | — |
| `mdm_attributes` | Class | No | See below | — |
| `custom_attributes` | Map | No | Keys must match defined custom attribute names | — |

### Nested Class: `mdm_attributes`

| Attribute | Type | Required |
|-----------|------|----------|
| `compliance_status` | Boolean | No |
| `encrypted` | Boolean | No |
| `enrolled` | Boolean | No |
| `imei` | String | No |
| `jail_broken` | Boolean | No |
| `manufacturer` | String | No |
| `model` | String | No |
| `os` | String | No |
| `phone_number` | String | No |
| `pin_lock` | Boolean | No |
| `reachable` | Boolean | No |
| `serial` | String | No |
| `server_name` | String | No |

## Configuration Examples

### Basic Endpoint Registration

```yaml
ise:
  identity_management:
    endpoints:
      - mac: FF:FF:FF:FF:FF:FF
        description: My endpoint
        endpoint_identity_group: Blocked List
        static_profile_assignment: false
        static_group_assignment: true
```

### With Profile Assignment

```yaml
ise:
  identity_management:
    endpoints:
      - mac: FF:FF:FF:FF:FF:FF
        description: My endpoint
        static_profile_assignment: true
        profile_name: Cisco-Device
        static_group_assignment: false
```

### With Custom Attributes

```yaml
ise:
  identity_management:
    endpoint_custom_attributes:
      - name: isMobile
        type: Boolean
    endpoints:
      - mac: FF:FF:FF:FF:FF:FF
        description: My endpoint
        static_profile_assignment: false
        static_group_assignment: false
        custom_attributes:
          isMobile: "true"
```

## Key Notes

- **MAC Format**: Must follow standard colon-separated hexadecimal notation
- **Profile Resolution**: Use `profile_name` for name-based lookup OR `profile_id` for direct ID reference
- **Custom Attributes**: Keys must correspond to previously defined `endpoint_custom_attributes` entries
