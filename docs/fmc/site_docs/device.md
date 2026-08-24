# FMC Device Configuration

_Source: https://netascode.cisco.com/docs/data_models/fmc/devices/device/_
_Fetched: 2026-08-18_

## Overview

Manages security appliances including interfaces, routing, BGP, and policy assignments.

**Note:** Device registration on cdFMC is not supported. Devices must be registered via Security Cloud Control (SCC).

**GUI Location:** `Devices` → `Device Management` → `Device`

## Device Configuration

### Core Properties

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.+ -]{1,64}$` | Yes | — |
| **host** | String | — | No | — |
| **registration_key** | String | — | No | — |

### Policy Assignment

| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| **access_control_policy** | String | No | — |
| **nat_policy** | String | No | — |
| **health_policy** | String | No | — |
| **platform_settings** | String | No | — |
| **remote_access_vpn** | String | No | — |

### Licensing & Performance

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **licenses** | List | `ESSENTIALS`, `IPS`, `URL`, `MALWARE_DEFENSE`, `CARRIER`, `SECURE_CLIENT_PREMIER`, `SECURE_CLIENT_PREMIER_ADVANTAGE`, `SECURE_CLIENT_VPNOnly`, `BASE`, `THREAT`, `PROTECT`, `CONTROL`, `URLFilter`, `MALWARE`, `VPN`, `SSL` | No | — |
| **nat_id** | String | — | No | — |
| **performance_tier** | Choice | `FTDv`, `FTDv5`, `FTDv10`, `FTDv20`, `FTDv30`, `FTDv50`, `FTDv100`, `Legacy` | No | — |

### Engine & Operational Settings

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **snort_engine** | Choice | `SNORT2`, `SNORT3` | No | `SNORT3` |
| **prohibit_packet_transfer** | Boolean | true/false | No | `true` |
| **deploy** | Boolean | true/false | No | — |
| **object_group_search** | Boolean | true/false | No | `true` |

## BGP General Settings

### Basic

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **as_number** | String | — | Yes | — |
| **router_id** | String | — | No | `AUTOMATIC` |

### Timers

| Attribute | Type | Range | Default |
|-----------|------|-------|---------|
| **aggregate_timer** | Integer | 6–60 | `30` |
| **hold_time** | Integer | 0–65535 | `180` |
| **keepalive_interval** | Integer | 0–65535 | `60` |
| **min_hold_time** | Integer | 0–65535 | `0` |
| **graceful_restart_restart_time** | Integer | 1–3600 | `120` |
| **graceful_restart_stale_path_time** | Integer | 1–3600 | `360` |
| **scanning_interval** | Integer | 5–60 | `60` |

### Path Selection

| Attribute | Type | Default |
|-----------|------|---------|
| **default_local_preference** | Integer (0–4294967295) | `100` |
| **compare_med_from_different_neighbors** | Boolean | `false` |
| **compare_router_id_in_path** | Boolean | `false` |
| **enforce_first_peer_as** | Boolean | `true` |
| **graceful_restart** | Boolean | `false` |
| **log_neighbor_changes** | Boolean | `true` |

## VRF Configuration

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.+ -]{1,64}$` | Yes | — |
| **description** | String | Max: 255 characters | No | — |
| **bgp** | Class | BGP config | No | — |
| **physical_interfaces** | List | — | No | — |
| **etherchannel_interfaces** | List | — | No | — |
| **sub_interfaces** | List | — | No | — |
| **loopback_interfaces** | List | — | No | — |
| **virtual_tunnel_interfaces** | List | — | No | — |
| **ipv4_static_routes** | List | — | No | — |
| **ipv6_static_routes** | List | — | No | — |
| **bfds** | List | — | No | — |

## Physical Interface Configuration

### Basic

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | — | Yes | — |
| **mode** | Choice | `INLINE`, `PASSIVE`, `TAP`, `ERSPAN`, `NONE`, `SWITCHPORT` | No | `NONE` |
| **enabled** | Boolean | true/false | No | `true` |
| **description** | String | Max: 255 chars | No | — |

### Physical Layer

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **duplex** | Choice | `AUTO`, `FULL`, `HALF` | No | — |
| **auto_negotiation** | Boolean | true/false | No | — |
| **fec_mode** | Choice | `AUTO`, `CL108RS`, `CL74FC`, `CL91RS`, `DISABLE` | No | — |
| **flow_control_send** | Boolean | true/false | No | `false` |

### IPv4 Configuration

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **ipv4_static_address** | IP | — | No | — |
| **ipv4_static_netmask** | Integer | 1–31 | No | — |
| **ipv4_dhcp_obtain_default_route** | Boolean | true/false | No | — |
| **ipv4_pppoe_authentication** | Choice | `PAP`, `CHAP`, `MSCHAP` | No | — |

### Security & Monitoring

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **anti_spoofing** | Boolean | true/false | No | — |
| **sgt_propagate** | Boolean | true/false | No | `false` |
| **ip_based_monitoring** | Boolean | true/false | No | — |
| **ip_based_monitoring_type** | Choice | `AUTO`, `PEER_IPV4`, `PEER_IPV6`, `AUTO4`, `AUTO6` | No | — |
