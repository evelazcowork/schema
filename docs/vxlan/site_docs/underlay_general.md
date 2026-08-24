# VXLAN Underlay General Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/underlay/underlay_general/_
_Fetched: 2026-08-18_

## Overview

Foundational network settings for fabric routing, IP allocation, and interface behavior.

## Data Model

### general (vxlan.underlay)

| Attribute | Type | Allowed Values | Required | Default |
|-----------|------|-----------------|----------|---------|
| `routing_protocol` | Choice | `ospf`, `is-is` | No | `ospf` |
| `enable_ipv6_underlay` | Boolean | true/false | No | `false` |
| `replication_mode` | Choice | `multicast`, `ingress` | No | `multicast` |
| `manual_underlay_allocation` | Boolean | true/false | No | `false` |
| `underlay_routing_loopback_id` | Integer | 0–1023 | No | `0` |
| `underlay_vtep_loopback_id` | Integer | 0–1023 | No | `1` |
| `underlay_routing_protocol_tag` | String | Any string | No | `UNDERLAY` |
| `intra_fabric_interface_mtu` | Integer | Max 9216 | No | `9216` |
| `layer2_host_interface_mtu` | Integer | Max 9216 | No | `9216` |
| `unshut_host_interfaces` | Boolean | true/false | No | `true` |

## Manual Allocation Mode

When `manual_underlay_allocation` is enabled:

**Limitations:** IPv6 not supported

**Required Sections:**
- `vxlan.underlay.ipv4` — fabric interface numbering strategy
- `vxlan.underlay.multicast` — anycast RP for multicast replication

**Key Points:**
- Standalone leaves need routing and VTEP loopback IPs
- vPC pairs need secondary VTEP VIP (shared virtual IP)
- Unnumbered fabric interfaces avoid per-link subnet allocation
- P2P links require explicit subnets

## Configuration Example

```yaml
vxlan:
  underlay:
    general:
      routing_protocol: ospf
      enable_ipv6_underlay: false
      replication_mode: multicast
      manual_underlay_allocation: false
      underlay_routing_loopback_id: 0
      underlay_vtep_loopback_id: 1
      underlay_routing_protocol_tag: UNDERLAY
      intra_fabric_interface_mtu: 9216
      layer2_host_interface_mtu: 9216
      unshut_host_interfaces: true
```
