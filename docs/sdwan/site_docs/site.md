# SD-WAN: Site
_Source: https://netascode.cisco.com/docs/data_models/sdwan/sites/site/_
_Date: 2026-08-18_

## Overview
The Site data model manages site and device-specific configuration within SD-WAN environments, including device variables and policy assignments.

## Class: `sdwan.sites`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `id` | Integer | Yes | Range: 1 to 4,294,967,295 |
| `routers` | List | Yes | Router objects |

## Router Configuration

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `chassis_id` | String | Yes | - |
| `management_ip_variable` | String | No | Regex pattern enforced |
| `configuration_group` | String | No | Max 128 chars, no special chars |
| `configuration_group_deploy` | Boolean | No | Default: `true` |
| `policy_group` | String | No | Max 128 chars, no special chars |
| `policy_group_deploy` | Boolean | No | Default: `true` |
| `tags` | List[String] | No | Max 128 chars each |
| `topology_label` | String | No | - |
| `model` | Choice | No | 60+ hardware models supported |
| `device_template` | String | No | Max 128 chars, no special chars |
| `device_variables` | Map | No | Key-value pairs |
| `policy_variables` | Map | No | Key-value pairs |

## Supported Device Models
C1111-4P, C1113-8P, C1121-4P, C8000V, C8200-1N-4T, C8300 series, C8500 series, ISR4000+ series, IR8000+ series

## Common Device Variables
- `system_ip`, `site_id`, `host_name`
- `vpn0_inet_ip`, `vpn0_inet_mask` (IPv4)
- `vpn0_inet_ipv6` (IPv6)
- `motd_banner`
- `vpn512_mgmt_int_ip`, `vpn512_mgmt_int_mask` (Management VPN)

## Key Notes
- **Dual Device Configuration**: Requires either `tags` (v20.15) or `topology_label` (v20.18+)
- **Deployment Control**: Both configuration and policy groups support independent deployment flags
- **Template Assignment**: Device templates support comprehensive variable substitution
