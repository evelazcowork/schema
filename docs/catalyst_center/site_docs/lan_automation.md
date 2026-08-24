# Catalyst Center: LAN Automation
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/lan_automation/lan_automation/_
_Date: 2026-08-18_

## Overview
LAN Automation streamlines access layer switch deployment through automated discovery, configuration, and onboarding. Uses a seed device to discover downstream switches via CDP/LLDP, allocates IP addresses from dedicated pools, and provisions devices into the site hierarchy.

## Root Object: `lan_automation`

| Attribute | Type | Required |
|-----------|------|----------|
| **devices** | List | No |
| **links** | List | No |

## Device Configuration: `devices`

| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| **name** | String | Yes | - | - |
| **status** | Choice | Yes | `START`, `STOP` | - |
| **discovered_device_site_name_hierarchy** | String | Yes | - | - |
| **primary_device_management_ip_address** | IP | Yes | - | - |
| **secondary_device_management_ip_address** | IP | No | - | - |
| **primary_device_interface_names** | List[String] | No | - | - |
| **ip_pools** | List | No | See below | - |
| **multicast_enabled** | Boolean | No | - | - |
| **host_name_prefix** | String | No | - | - |
| **isis_domain_password** | String | No | - | - |
| **advertise_lan_automation_routes_into_bgp** | Boolean | No | - | - |
| **discovery_level** | Integer | No | 1-5 | - |
| **discovery_timeout** | Integer | No | 20-10080 (minutes) | - |
| **discovery_devices** | List | No | See below | - |

## Link Operations: `links`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | - |
| **action** | Choice | Yes | `ADD_LINK`, `DELETE_LINK` |
| **primary_device_management_ip_address** | IP | Yes | - |
| **primary_device_interface_name** | String | Yes | - |
| **secondary_device_management_ip_address** | IP | Yes | - |
| **secondary_device_interface_name** | String | Yes | - |
| **ip_pool_name** | String | No | - |

### `ip_pools`
| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | - |
| **role** | Choice | No | `PRINCIPAL_IP_ADDRESS_POOL`, `LINK_OVERLAPPING_IP_POOL` |

### `discovery_devices`
| Attribute | Type | Required |
|-----------|------|----------|
| **device_serial_number** | String | Yes |
| **device_host_name** | String | No |
| **device_site_name_hierarchy** | String | No |
| **device_management_ip_address** | IP | No |

## Key Notes
- Primarily used for SDA fabric underlay provisioning
- Discovery timeout ranges from 20 to 10,080 minutes
- Discovery level determines hop depth (1-5)
- Link operations support incremental DAY-N modifications
- Prerequisite: Create an IP pool of type `LAN` and assign it to the target site
