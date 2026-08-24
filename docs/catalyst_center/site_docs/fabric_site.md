# Catalyst Center: Fabric Site
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/fabric/fabric_site/_
_Date: 2026-08-18_

## Overview
Fabric Sites define the SD-Access fabric boundary within site hierarchies, activating Software-Defined Access functionality including micro-segmentation, policy enforcement, and automated underlay/overlay provisioning.

**Location in GUI**: Provision > SD-Access > Fabric Sites

## Root Level: `fabric`
| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| `fabric_sites` | List | No | — |

## `fabric_sites` Object

| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| `name` | String | **Yes** | — |
| `authentication_template` | Object | No | — |
| `pub_sub_enabled` | Boolean | No | false |
| `reconfigure` | Boolean | No | — |
| `l3_virtual_networks` | List[String] | No | — |
| `l2_virtual_networks` | List[Object] | No | — |
| `anycast_gateways` | List[Object] | No | — |
| `wireless_ssids` | List[Object] | No | — |
| `fabric_zones` | List[Object] | No | — |
| `multicast` | Object | No | — |

## `authentication_template`

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `name` | String | **Yes** | "No Authentication" | — |
| `dot1x_to_mab_fallback_timeout` | Integer | No | — | 3-120 |
| `wake_on_lan` | Boolean | No | — | — |
| `number_of_hosts` | Choice | No | — | `Unlimited`, `Single` |
| `bpdu_guard` | Boolean | No | — | — |
| `authentication_order` | Choice | No | — | `mac`, `dot1x` |
| `pre_auth_acl` | Object | No | — | — |

## `l2_virtual_networks`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `name` | String | **Yes** | — |
| `vlan_name` | String | No | — |
| `vlan_id` | Integer | No | 2-4093 |
| `traffic_type` | Choice | No | `DATA`, `VOICE` |
| `fabric_enabled_wireless` | Boolean | No | — |
| `associated_l3_virtual_network_name` | String | No | — |

## `anycast_gateways`

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| `ip_pool_name` | String | **Yes** | — | — |
| `pool_type` | Choice | No | — | `EXTENDED_NODE`, `FABRIC_AP`, or Null |
| `auto_generate_vlan_name` | Boolean | No | false | — |
| `vlan_name` | String | No | — | — |
| `vlan_id` | Integer | No | — | 2-4093 |
| `security_group_name` | String | No | — | — |
| `ip_directed_broadcast` | Boolean | No | false | — |
| `intra_subnet_routing_enabled` | Boolean | No | false | — |
| `multiple_ip_to_mac_addresses` | Boolean | No | false | — |
| `supplicant_based_extended_node_onboarding` | Boolean | No | — | — |
| `group_based_policy_enforcement_enabled` | Boolean | No | — | — |
| `layer2_flooding` | Boolean | No | false | — |
| `traffic_type` | Choice | No | DATA | `DATA`, `VOICE` |
| `critical_pool` | Boolean | No | false | — |
| `wireless_pool` | Boolean | No | false | — |
| `tcp_mss_adjustment` | Integer | No | — | 500-1440 |
| `l3_virtual_network` | String | No | — | — |

## `wireless_ssids`

| Attribute | Type | Required |
|-----------|------|----------|
| `name` | String | **Yes** |
| `vlan_name` | String | **Yes** |

## `fabric_zones`

| Attribute | Type | Required |
|-----------|------|----------|
| `name` | String | **Yes** |
| `authentication_template` | Object | No |
| `l3_virtual_networks` | List[String] | No |
| `anycast_gateways` | List[String] | No |
| `l2_virtual_networks` | List[String] | No |

## `multicast`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `replication_mode` | Choice | No | `NATIVE_MULTICAST`, `HEADEND_REPLICATION` |
| `wireless_multicast_enabled` | Boolean | No | — |
| `virtual_networks` | List[Object] | No | — |

## `pre_auth_acl`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `enabled` | Boolean | No | — |
| `implicit_action` | Choice | No | `DENY`, `PERMIT` |
| `description` | String | No | — |
| `access_contracts` | List[Object] | No | — |

### `access_contracts`
| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `action` | Choice | **Yes** | `PERMIT`, `DENY` |
| `port` | Choice | **Yes** | `domain`, `bootpc`, `bootps` |
| `protocol` | Choice | **Yes** | `TCP`, `UDP`, `TCP_UDP` |

## Key Notes
- Fabric sites contain Border Devices, Virtual Networks, Anycast Gateways, and Port Assignments
- SDA fabric configurations only
- VLAN IDs constrained to 2-4093
- TCP MSS adjustment ranges from 500-1440 bytes
