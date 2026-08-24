# vPC (Virtual Port Channel) Configuration - NX-OS Data Model

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/vpc/
> Retrieved: 2026-08-18

## Overview

Virtual Port Channel enables paired NX-OS switches to function as a single logical entity, providing active-active redundancy and improved bandwidth utilization. The implementation supports domain management, keepalive mechanisms, and multiple optimization features.

## Core Configuration Structure

### Primary vPC Domain Class

**Location:** `nxos.devices.configuration.vpc`

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `domain_id` | Integer | 1-1000 | Yes | Unique vPC domain identifier |
| `auto_recovery` | Boolean | true/false | No | Enable automatic recovery after reboot |
| `auto_recovery_reload_delay` | Integer | 60-3600 sec | No | Delay before recovery activation |
| `delay_restore` | Integer | 1-3600 sec | No | Interface restoration delay |
| `delay_restore_orphan_port` | Integer | 0-300 sec | No | Orphaned port restoration timing |
| `delay_restore_interface_vlan` | Integer | 1-3600 sec | No | VLAN interface restoration |
| `delay_peer_link` | Integer | 0-7200 sec | No | Peer link restoration delay |
| `dscp` | Integer | 0-63 | No | QoS marking for keepalive |
| `fast_convergence` | Boolean | true/false | No | Enable rapid STP convergence |
| `graceful_consistency_check` | Boolean | true/false | No | Consistency validation mode |
| `layer3_peer_router` | Boolean | true/false | No | L3 peer routing capability |
| `layer3_peer_router_syslog` | Boolean | true/false | No | Log L3 peer router events |
| `layer3_peer_router_syslog_interval` | Integer | 1-3600 sec | No | Logging interval |
| `mac_address_bpdu_source_version_2` | Boolean | true/false | No | BPDU source MAC format |
| `peer_gateway` | Boolean | true/false | No | Route traffic destined to peer MAC |
| `peer_switch` | Boolean | true/false | No | Optimize STP convergence |
| `role_priority` | Integer | 1-65535 | No | Election priority value |
| `system_mac` | String | N/A | No | Virtual system MAC address |
| `system_priority` | Integer | 1-65535 | No | System priority for election |
| `track` | Integer | 0-500 | No | Object tracking ID |
| `virtual_peer_link_destination` | IP Address | N/A | No | Peer link destination IP |
| `virtual_peer_link_source` | IP Address | N/A | No | Peer link source IP |
| `ip_arp_synchronize` | Boolean | true/false | No | Synchronize ARP between peers |
| `ipv6_nd_synchronize` | Boolean | true/false | No | Synchronize IPv6 ND entries |
| `peer_link_port_channel` | Integer | 1-4096 | No | Port-channel ID for peer link |

### Keepalive Configuration

**Location:** `nxos.devices.configuration.vpc.keepalive`

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `destination_ip` | IP Address | Valid IP | Yes | Peer keepalive receiver |
| `source_ip` | IP Address | Valid IP | Yes | Keepalive origination point |
| `hold_timeout` | Integer | 3-10 sec | No | Detection timeout window |
| `interval` | Integer | 400-10000 msec | No | Keepalive transmission interval |
| `timeout` | Integer | 3-20 sec | No | Keepalive failure threshold |
| `udp_port` | Integer | 1-65535 | No | Keepalive UDP port |
| `vrf` | String | Any VRF name | No | Management VRF assignment |
| `precedence` | Integer or Choice | 0-7 or named values | No | IP precedence marking |
| `tos` | Integer or Choice | 0-15 or named values | No | Type of Service marking |
| `tos_byte` | Integer | 0-255 | No | Complete TOS byte value |

**Precedence Options:** network, internet, critical, flash-override, flash, immediate, priority, routine

**ToS Options:** min-delay, max-throughput, max-reliability, min-monetary-cost, normal

### VLAN Exclusion Classes

#### dual_active_exclude_interface_vlans

Excludes specific VLANs from dual-active detection:
- `ids`: List of individual VLAN IDs (1-4094)
- `ranges`: List of VLAN ranges with `from` and `to` (1-4094)

#### peer_gateway_exclude_vlans

Excludes VLANs from peer gateway functionality using identical structure.

## Usage Examples

**Basic Configuration:** Domain setup with keepalive over management VRF and auto-recovery enabled.

**Advanced Setup:** Includes delay restore timers, peer switch optimization, and STP fast convergence.

**Full-Featured:** Comprehensive configuration with L3 peer routing, ARP/ND synchronization, and system priority settings.
