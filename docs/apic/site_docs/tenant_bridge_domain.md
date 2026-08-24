# Bridge Domain

_Source: https://netascode.cisco.com/docs/data_models/apic/tenants/bridge_domain/_
_Fetched: 2026-08-18_

## Overview

A Bridge Domain (BD) in Cisco ACI defines a layer-2 forwarding domain, equivalent to traditional VLANs. BDs are tenant components requiring VRF association.

## Core Attributes

### Basic Identification

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **alias** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Max 128 chars | No | — |
| **vrf** | String | Name reference | **Yes** | — |
| **ndo_managed** | Boolean | true/false | No | `false` |

### MAC Configuration

| Attribute | Type | Default |
|-----------|------|---------|
| **mac** | MAC address | `00:22:BD:F8:19:FF` |
| **virtual_mac** | MAC or `not-applicable` | `not-applicable` |

### Layer 2 Flooding Behavior

| Attribute | Type | Default |
|-----------|------|---------|
| **arp_flooding** | Boolean | `true` |
| **unknown_unicast** | Choice: `flood`, `proxy` | `flood` |
| **unknown_ipv4_multicast** | Choice: `flood`, `opt-flood` | `flood` |
| **unknown_ipv6_multicast** | Choice: `flood`, `opt-flood` | `flood` |
| **multi_destination_flooding** | Choice: `bd-flood`, `encap-flood`, `drop` | `bd-flood` |

### Layer 3 & Routing

| Attribute | Type | Default |
|-----------|------|---------|
| **unicast_routing** | Boolean | `true` |
| **advertise_host_routes** | Boolean | `false` |
| **ip_dataplane_learning** | Boolean | `true` |
| **limit_ip_learn_to_subnets** | Boolean | `true` |

### Advanced Features

| Attribute | Type | Default |
|-----------|------|---------|
| **ep_move_detection** | Boolean | `false` |
| **clear_remote_mac_entries** | Boolean | `false` |
| **l3_multicast** | Boolean | `false` |
| **multicast_arp_drop** | Boolean | `false` |
| **pim_source_filter** | String (policy name) | — |
| **pim_destination_filter** | String (policy name) | — |
| **legacy_mode_vlan** | Integer (1-4094) | — |

### Associated Objects

| Attribute | Type | Purpose |
|-----------|------|---------|
| **l3outs** | List of strings | Layer 3 external network associations |
| **igmp_interface_policy** | String | IGMP interface settings |
| **igmp_snooping_policy** | String | IGMP snooping settings |
| **nd_interface_policy** | String | IPv6 Neighbor Discovery |
| **endpoint_retention_policy** | String | Endpoint lifecycle management |
| **netflow_monitor_policies** | List | Flow monitoring configuration |

## Subnets

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **ip** | IP (CIDR) | — | **Yes** | — |
| **description** | String | Max 128 chars | No | — |
| **primary_ip** | Boolean | — | No | `false` |
| **public** | Boolean | — | No | `false` |
| **shared** | Boolean | — | No | `false` |
| **virtual** | Boolean | — | No | `false` |
| **igmp_querier** | Boolean | — | No | `false` |
| **nd_ra_prefix** | Boolean | — | No | `true` |
| **no_default_gateway** | Boolean | — | No | `false` |
| **ip_dataplane_learning** | Boolean | — | No | — |
| **nd_ra_prefix_policy** | String | Policy name | No | — |

## DHCP Labels

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **dhcp_relay_policy** | String | Max 64 chars | **Yes** |
| **dhcp_option_policy** | String | Max 64 chars | No |
| **scope** | Choice | `infra`, `tenant` | No (default: `tenant`) |

## Netflow Monitor Policies

| Attribute | Type | Constraints | Default |
|-----------|------|-------------|---------|
| **name** | String | Max 64 chars | — |
| **ip_filter_type** | Choice | `ipv4`, `ipv6`, `ce`, `unspecified` | `ipv4` |

## VXLAN Stretch

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **normalized_vni** | Integer | 1-16777215 | **Yes** |
| **border_gateway_set_policy** | String | Max 64 chars | **Yes** |

## Key Notes

- BD with subnets and `unicast_routing: true` = Layer-3 BD (default)
- BD without subnets and `unicast_routing: false` = Layer-2 BD
- Subnet-level `ip_dataplane_learning` controls learning for HA scenarios
- `limit_ip_learn_to_subnets: true` prevents learning outside defined subnets
