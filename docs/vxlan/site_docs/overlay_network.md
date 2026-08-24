# VXLAN Overlay Network Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/overlay/overlay_network/_
_Fetched: 2026-08-18_

## Overview

Creates and manages networks within a VXLAN fabric — routing, VLAN mappings, DHCP, and switch port associations.

## Primary Network Attributes

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `name` | String | Yes | — | Immutable key |
| `is_l2_only` | Boolean | No | `false` | Layer 2-only mode (no routing) |
| `vrf_name` | String | No | — | Associated VRF |
| `net_id` | Integer | No | — | 1–16,777,214 (immutable) |
| `vlan_id` | Integer | No | — | 1–4,094 |
| `vlan_name` | String | No | — | VLAN description |
| `int_desc` | String | No | — | Interface description |

## Gateway & Routing

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `gw_ip_address` | IP | No | — | CIDR notation |
| `gw_ipv6_address` | String | No | — | IPv6 gateway |
| `secondary_ip_addresses` | List | No | — | Additional subnets |
| `route_tag` | Integer | No | 12345 | 0–4,294,967,295 |
| `route_target_both` | Boolean | No | `false` | Enable RT both |
| `l3gw_on_border` | Boolean | No | `false` | Border leaf gateway |

## Multicast & Advanced

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `multicast_group_address` | IP | No | 239.1.1.1 | Valid multicast IP |
| `arp_suppress` | Boolean | No | `false` | ARP suppression |
| `mtu_l3intf` | Integer | No | 9216 | L3 interface MTU |
| `trm_enable` | Boolean | No | `false` | Tenant routed mode |

## DHCP Configuration

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `dhcp_loopback_id` | Integer | No | — | 0–1,023 |
| `dhcp_servers` | List | No | — | Server entries |

**DHCP Server Entry:**
- `ip_address` (IP, required)
- `vrf` (String, required)

## NetFlow

| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| `netflow_enable` | Boolean | No | `false` |
| `vlan_netflow_monitor` | String | No | — |

## Network Attach Groups

### Structure

| Attribute | Type | Required |
|-----------|------|----------|
| `name` | String | Yes |
| `switches` | List | No |

### Switch Mapping

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `hostname` | String | Yes | — |
| `ports` | List[String] | No | Ethernet/Port-channel format |

**Valid port formats:** `Ethernet1/23`, `eth1/23`, `e1/23`, `Port-channel10`, `po10`

## Secondary IP Addresses

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `ip_address` | IP | Yes | CIDR notation |
| `route_tag` | Integer | No | 0–4,294,967,295 |

## Key Constraints

- **Immutable fields**: `name` and `net_id` cannot be modified after creation
- **Mutable fields**: VLAN ID, gateway settings, DHCP, port attachments
- **Deletion**: Disabled by default; enable with `network_delete_mode: true`
