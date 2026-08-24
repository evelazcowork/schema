# Hyperfabric - System User

> Source: https://netascode.cisco.com/docs/data_models/hyperfabric/system/user/
> Fetched: 2026-08-18

## Overview

A User represents a Cisco.com account authorized to access a specific Cisco Nexus Hyperfabric Organization with a designated role reflecting privilege level.

**GUI Location:** `Administration` > `User management`
**Status:** Not yet released

## Attributes (`hyperfabric.users`)

| Attribute | Type | Allowed Values | Required | Default | Notes |
|-----------|------|----------------|----------|---------|-------|
| **email** | String | — | Yes | — | Cisco.com account email address |
| **role** | Choice | `ADMIN`, `READ_WRITE`, `READ_ONLY` | Yes | `READ_ONLY` | Privilege level |
| **enabled** | Boolean | `true`, `false` | No | `true` | Activation status |
| **labels** | List (String) | — | No | — | Optional categorization |

## Example

```yaml
hyperfabric:
  users:
    - email: abc@cisco.com
      role: ADMIN
      enabled: true
      labels:
        - production
        - tier1
```

## Notes

- Email field is mandatory for user creation
- Role selection defaults to read-only access if unspecified
- Users are enabled by default upon creation
