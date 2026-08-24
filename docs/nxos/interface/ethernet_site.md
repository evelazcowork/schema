# NX-OS Ethernet Interface Configuration

> Source: https://netascode.cisco.com/docs/data_models/nxos/interface/ethernet/
> Retrieved: 2026-08-18

## Core Purpose

Ethernet interfaces provide fundamental physical connectivity for NX-OS devices, supporting various speeds from 100m to 800g with comprehensive Layer 2 switching and Layer 3 routing capabilities.

## Primary Configuration Classes

### Ethernet Interface (ethernets)

**Physical Properties:**

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `id` | String | — | **Yes** | Interface identifier |
| `speed` | Choice | auto, 100m, 1g, 10g, 25g, 40g, 50g, 100g, 200g, 400g, 800g | No | — |
| `duplex` | Choice | auto, full, half | No | — |
| `mtu` | Integer | 576-9216 | No | — |
| `fec` | Choice | fc-fec, rs-fec, auto, etc. | No | Forward error correction |

**Administrative:**

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `shutdown` | Boolean | true/false | No | Disable interface |
| `description` | String | — | No | Text label |
| `bandwidth` | Integer | 0-3,200,000,000 | No | — |
| `vrf` | String | — | No | VRF assignment |

**Advanced Features:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `link_debounce_time` | Integer | 0-20000ms | — |
| `packet_timestamp` | Choice | ingress, egress, both | — |
| `uni_directional_ethernet` | Choice | send-only, receive-only | — |

### Switchport Configuration

Layer 2 switching options:

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `mode` | Choice | access, trunk, fex-fabric, dot1q-tunnel, promiscuous | — |
| `access_vlan` | Integer | 1-4094 | — |
| `trunk_native_vlan` | Integer | 1-4094 | — |
| `voice_vlan` | Integer | 1-4092 | With tagging options |

### Protocol Support

The interface supports sub-configurations for:
- OSPF
- OSPFv3
- PIM
- IS-IS
- HSRP
- BFD
- PTP

Each with respective interface-level parameters.
