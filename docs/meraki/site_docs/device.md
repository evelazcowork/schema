# Meraki Device Configuration

_Source: https://netascode.cisco.com/docs/data_models/meraki/devices/devices/_
_Fetched: 2026-08-18_

## Overview

Organization-level management of Meraki devices — claiming, tagging, location, and device-specific configs.

**Dashboard Location:** Organization → Configure → General → Claim devices

## Device Attributes

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `serial` | String | Pattern: `^[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$` | No | — |
| `name` | String | 1–127 chars | No | — |
| `tags` | List | String items, 1–255 chars each | No | — |
| `lat` | Number | -90 to 90 | No | — |
| `lng` | Number | -180 to 180 | No | — |
| `address` | String | 1–1024 chars | No | — |
| `notes` | String | 1–1024 chars | No | — |
| `move_map_marker` | Boolean | true/false | No | — |
| `floor_plan_name` | String | 1–127 chars | No | — |
| `switch_profile_name` | String | 1–127 chars | No | — |
| `sensor_commands` | Choice | `enableDownstreamPower`, `disableDownstreamPower`, `cycleDownstreamPower`, `refreshData` | No | — |
| `template_name` | String | 1–127 chars | No | — |

## Nested Configuration Classes

### appliance
- `name` (String: 1-127)
- `vmx_authentication_token` (String)
- `radio_settings` (Class)
- `uplinks_settings` (Class)

### cellular_sims
- `sims` (List)
- `sim_ordering` (List: sim1, sim2, sim3)
- `sim_failover` (Class)

### cellular_gateway
- `name` (String: 1-127)
- `lan` (Class)
- `port_forwarding_rules` (List)

### management_interface
- `wan1` / `wan2` (Class: WAN config)
- `lan_ip` (Class)

### switch
- `name` (String: 1-127)
- `ports` (List)
- `routing_interfaces_dhcp` (Class)
- `routing_static_routes` (List)
- `warm_spare` (Class)

### switch_routing_interfaces
| Attribute | Type | Constraints |
|-----------|------|-------------|
| `name` | String | 1-127 |
| `subnet` | String | CIDR format |
| `interface_ip` | IP | Valid IP |
| `multicast_routing` | Choice | `IGMP snooping querier`, `disabled`, `enabled` |
| `vlan_id` | Integer/String | 1-4094 |
| `default_gateway` | IP | Valid IP |
| `ospf_settings` | Class | OSPF routing |

### wireless
- `name` (String: 1-127)
- `bluetooth_settings` (Class)
- `radio_settings` (Class)
