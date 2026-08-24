# Meraki Switch STP Configuration

_Source: https://netascode.cisco.com/docs/data_models/meraki/networks_switch/general_settings/stp/_
_Fetched: 2026-08-18_

## Overview

Switch Spanning Tree Protocol (STP) configuration provides loop prevention and network topology management.

## Data Model Structure

### Root Class: `switch`

**Location:** `meraki.domains.organizations.networks`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `stp` | Class | `[stp]` | No | — |

### Class: `stp`

**Location:** `meraki.domains.organizations.networks.switch`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `stp_bridge_priority` | List | `[stp_bridge_priority]` | No | — |
| `rstp` | Boolean | `true`, `false` | No | — |

### Class: `stp_bridge_priority`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `switch_profiles` | List | String [min: 1, max: 127 chars] | No | — |
| `switches` | List | String [min: 1, max: 127 chars] | No | — |
| `stacks` | List | String [min: 1, max: 127 chars] | No | — |
| `stp_priority` | Integer | Range: 0–61440 | **Yes** | — |

## Configuration Example

```yaml
meraki:
  domains:
    - name: example_domain
      organizations:
        - name: example_org
          networks:
            - name: example_network
              switch:
                stp:
                  rstp: true
                  stp_bridge_priority:
                    - stacks:
                        - "DEV_CORE"
                      stp_priority: 28672
```

## Notes

- At least one targeting method (`switch_profiles`, `switches`, or `stacks`) should be specified per priority entry
- Priority values determine root bridge election; lower values = higher priority
- RSTP provides significantly faster convergence (2-3 seconds vs 30-50 seconds classic STP)
