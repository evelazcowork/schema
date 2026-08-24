# NX-OS VLAN Configuration

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/vlan/
> Retrieved: 2026-08-18

## Overview

VLAN (Virtual Local Area Network) configuration enables logical network segmentation by creating isolated broadcast domains within NX-OS devices. The configuration supports VXLAN overlay integration, bridge modes, cross-connect capabilities, and fabric-path topologies for data center deployments.

## Data Model Structure

### Root Configuration

**Location:** `nxos.devices.configuration.vlan`

| Attribute | Type | Mandatory | Details |
|-----------|------|-----------|---------|
| `vlans` | List | No | Container for VLAN list entries |

---

## VLAN Entry Attributes

**Location:** `nxos.devices.configuration.vlan.vlans`

### Core Identification

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| `id` | Integer | Range: 1–4094 | **Yes** | — |
| `name` | String | — | No | — |
| `vni` | Integer | — | No | — |

### Administrative & Operational State

| Attribute | Type | Values | Mandatory | Default |
|-----------|------|--------|-----------|---------|
| `state_active` | Boolean | `true`, `false` | No | — |
| `long_name` | Boolean | `true`, `false` | No | — |

### Forwarding & Bridge Configuration

| Attribute | Type | Values | Mandatory | Default |
|-----------|------|--------|-----------|---------|
| `bridge_mode` | Choice | `ip`, `mac` | No | — |
| `forwarding_mode_route` | Boolean | `true`, `false` | No | — |
| `forwarding_mode_bridge` | Boolean | `true`, `false` | No | — |
| `mode` | Choice | `ce`, `fabric-path` | No | — |

### Advanced Features

| Attribute | Type | Values | Mandatory | Default |
|-----------|------|--------|-----------|---------|
| `untagged` | Boolean | `true`, `false` | No | — |
| `policy_enforced` | Boolean | `true`, `false` | No | — |
| `cross_connect` | Boolean | `true`, `false` | No | — |
| `mac_packet_classify` | Boolean | `true`, `false` | No | — |
| `vrf` | String | — | No | — |

---

## Usage Examples

### L2 VLAN with VNI Mapping

```yaml
nxos:
  devices:
    - name: LEAF1
      configuration:
        vlan:
          vlans:
            - id: 101
              name: BLUE_WEB_TIER
              vni: 10101
            - id: 102
              name: BLUE_APP_TIER
              vni: 10102
```

### L3 VNI for Symmetric IRB

```yaml
nxos:
  devices:
    - name: LEAF1
      configuration:
        vlan:
          vlans:
            - id: 1010
              name: BLUE_L3VNI
              vni: 11010
            - id: 1020
              name: GREEN_L3VNI
              vni: 11020
```

### Complete Mixed Configuration

```yaml
nxos:
  devices:
    - name: LEAF2
      configuration:
        vlan:
          vlans:
            # L2 VLANs
            - id: 101
              name: BLUE_WEB_TIER
              vni: 10101
            # L3 VNI
            - id: 1010
              name: BLUE_L3VNI
              vni: 11010
```

---

## Key Notes

- VLAN IDs range from 1 to 4094 (standard 802.1Q range)
- VNI values support VXLAN segment mapping (1–16777215)
- The configuration supports both Layer 2 and Layer 3 VLAN deployments
- Fabric-path mode is alternative to standard CE (Customer Edge) mode
- VRF associations enable multi-tenant routing separation
