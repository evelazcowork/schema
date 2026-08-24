# ISE Internal User Configuration

_Source: https://netascode.cisco.com/docs/data_models/ise/identity_management/internal_user/_
_Fetched: 2026-08-18_

## Overview

Configuration for internal users in Cisco ISE.
Location: `Administration` → `Identity Management` → `Identities` → `Users`

## Data Model Structure

### Root Level: `identity_management`

| Attribute | Type | Description |
|-----------|------|-------------|
| `internal_users` | List | Container for internal user definitions |

### Internal User Object: `internal_users`

#### Core Identity Attributes

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `name` | String | Yes | Regex: `^[\w\d_\-\. ]+$` | — |
| `description` | String | No | — | — |
| `enabled` | Boolean | No | true/false | `true` |

#### Contact Information

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `email` | String | No | — | — |
| `first_name` | String | No | — | — |
| `last_name` | String | No | — | — |

#### Authentication Credentials

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `password` | String | Yes | — | — |
| `enable_password` | String | No | — | — |
| `password_id_store` | String | No | — | `Internal Users` |

#### Password Management

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `change_password` | Boolean | No | true/false | `true` |
| `password_never_expires` | Boolean | No | true/false | — |

#### Group & Custom Data

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| `user_identity_groups` | List[String] | No | — | — |
| `custom_attributes` | Map | No | Key-value pairs | — |
| `account_name_alias` | String | No | — | — |

## Configuration Example

```yaml
ise:
  identity_management:
    internal_users:
      - name: ap-user
        enabled: true
        password: Cisco123
        first_name: AP
        last_name: User
        change_password: false
        user_identity_groups:
          - EAP-USERS
        password_id_store: Internal Users
        email: apuser@example.com
```

## Key Notes

- The `name` field pattern permits alphanumeric characters, underscores, hyphens, periods, and spaces
- Default identity store is `Internal Users`
- Password change enforcement defaults to `true` unless explicitly disabled
- User group associations link to pre-existing identity groups within ISE
