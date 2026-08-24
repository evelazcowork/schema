# Meraki Switch Ports Configuration

_Source: https://netascode.cisco.com/docs/data_models/meraki/networks_switch/switch_ports/_
_Fetched: 2026-08-18_

## Overview

Switch Ports Configuration enables granular control over individual switch port settings. Uses action batching for efficient bulk operations.

## Data Model Structure

### Root Element: `switch`

Located at: `meraki.domains.organizations.networks.devices`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **ports** | List | `[ports]` | No | — |

### Element: `ports`

#### Basic Configuration

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | min: 1, max: 127 | No | — |
| **tags** | List[String] | Each: min 1, max 255 | No | — |
| **enabled** | Boolean | true/false | No | — |
| **port_id_ranges** | List | `[port_id_ranges]` | No | — |

#### Port Type & Mode

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **type** | Choice | `access`, `routed`, `stack`, `trunk` | No | — |
| **link_negotiation** | String | min: 1, max: 127 | No | — |

#### VLAN Configuration

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **vlan** | Integer or String | 1-4094 or pattern-matched | No | — |
| **vlan_name** | String | min: 1, max: 127 | No | — |
| **voice_vlan** | Integer or String | 1-4094 or pattern-matched | No | — |
| **voice_vlan_name** | String | min: 1, max: 127 | No | — |
| **allowed_vlans** | Integer or String | 1-4094 or pattern-matched | No | — |

#### Security & Access Control

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **access_policy_type** | Choice | `Custom access policy`, `MAC allow list`, `Open`, `Sticky MAC allow list` | No | — |
| **access_policy_name** | String | min: 1, max: 127 | No | — |
| **mac_allow_list** | List[MAC] | — | No | — |
| **sticky_mac_allow_list** | List[MAC] | — | No | — |
| **sticky_mac_allow_list_limit** | Integer | 1-10 | No | — |
| **dai_trusted** | Boolean | true/false | No | — |
| **peer_sgt_capable** | Boolean | true/false | No | — |

#### Spanning Tree & Link Protection

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **stp_guard** | Choice | `bpdu guard`, `disabled`, `loop guard`, `root guard` | No | — |
| **rstp** | Boolean | true/false | No | — |
| **udld** | Choice | `Alert only`, `Enforce` | No | — |

#### Advanced Features

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **isolation** | Boolean | true/false | No | — |
| **storm_control** | Boolean | true/false | No | — |
| **dot3az** | Boolean | true/false | No | — |
| **poe** | Boolean | true/false | No | — |
| **flexible_stacking** | Boolean | true/false | No | — |

#### Scheduling & Policy

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **port_schedule_name** | String | min: 1, max: 127 | No | — |
| **adaptive_policy_group_name** | String | min: 1, max: 127 | No | — |

### Element: `profile`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **enabled** | Boolean | true/false | No | — |
| **iname** | String | min: 1, max: 127 | No | — |
| **name** | String | min: 1, max: 127 | No | — |

### Element: `port_id_ranges`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **from** | Integer or String | 1-48 or numeric pattern | **Yes** | — |
| **to** | Integer or String | 1-48 or numeric pattern | **Yes** | — |
| **slot** | Integer | — | No | — |
| **module** | String | — | No | — |

## Key Notes

- **Action Batching**: Enables efficient bulk operations across multiple ports
- **VLAN Name Resolution**: `vlan_name` and `voice_vlan_name` reference symbolic names resolved at apply time
- **Modular Switch Support**: `slot` and `module` fields for expansion module ports (format: `<slot>_<module>_<port>`)
- **Port ID Ranges**: Configure multiple ports simultaneously using `from`/`to` ranges
