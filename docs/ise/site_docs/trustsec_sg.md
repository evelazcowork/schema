# ISE TrustSec Security Group

_Source: https://netascode.cisco.com/docs/data_models/ise/trust_sec/security_group/_
_Fetched: 2026-08-18_

## Overview

Location: `Work Centers` → `TrustSec` → `Components` → `Security Groups`

Defines security group configuration for Cisco ISE TrustSec components.

## Data Structure

### trust_sec

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **security_groups** | List | `[security_groups]` | No | — |

### security_groups

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[\w\d_\-\.]+$` | **Yes** | — |
| **description** | String | No restrictions | No | — |
| **propagate_to_apic** | Boolean | true/false | No | `false` |
| **value** | Integer | Range: -1 to 65519 | **Yes** | — |

## Configuration Example

```yaml
ise:
  trust_sec:
    security_groups:
      - name: Sgt97
        description: Sgt97
        propagate_to_apic: false
        value: 97
```

## Key Notes

- **name** accepts alphanumeric characters plus underscores, hyphens, and periods
- **value** represents the Security Group Tag (SGT) number
- **propagate_to_apic** controls whether this security group syncs to Cisco ACI APIC
- All security groups require both a unique name and a numeric value
