# VRF (Virtual Routing and Forwarding)

_Source: https://netascode.cisco.com/docs/data_models/apic/tenants/vrf/_
_Fetched: 2026-08-18_

## Overview
Location: `Tenants` » `[Tenant Name]` » `Networking` » `VRFs`

## Core VRF Attributes

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **ndo_managed** | Boolean | true/false | No | false |
| **alias** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Max 128 chars | No | — |
| **data_plane_learning** | Boolean | true/false | No | true |
| **enforcement_direction** | Choice | ingress/egress | No | ingress |
| **enforcement_preference** | Choice | enforced/unenforced | No | enforced |
| **preferred_group** | Boolean | true/false | No | false |
| **endpoint_retention_policy** | String | Policy name reference | No | — |
| **transit_route_tag_policy** | String | Policy name reference | No | — |
| **dns_labels** | List | String array | No | — |

## BGP Configuration (nested under `bgp`)

- **timer_policy**: Route policy reference
- **ipv4_address_family_context_policy**: Context policy
- **ipv6_address_family_context_policy**: Context policy
- **ipv4_import_route_target**: List of route targets
- **ipv4_export_route_target**: List of route targets
- **ipv6_import_route_target**: List of route targets
- **ipv6_export_route_target**: List of route targets

## OSPF Configuration (nested under `ospf`)

- **timer_policy**: Route policy reference
- **ipv4_address_family_context_policy**: Context policy
- **ipv6_address_family_context_policy**: Context policy

## Prefix Leak Configuration

### Leaked Internal Subnets

| Field | Type | Constraint | Required |
|-------|------|-----------|----------|
| **prefix** | IP | CIDR notation | Yes |
| **public** | Boolean | true/false | No (default: false) |
| **destinations** | List | Destination objects | No |

### Leaked Internal Prefixes

| Field | Type | Constraint | Required |
|-------|------|-----------|----------|
| **prefix** | IP | CIDR notation | Yes |
| **public** | Boolean | true/false | No (default: false) |
| **from_prefix_length** | Integer | 0-128 | No |
| **to_prefix_length** | Integer | 0-128 | No |
| **destinations** | List | Destination objects | No |

### Leaked External Prefixes

| Field | Type | Constraint | Required |
|-------|------|-----------|----------|
| **prefix** | IP | CIDR notation | Yes |
| **from_prefix_length** | Integer | 1-128 | No |
| **to_prefix_length** | Integer | 1-128 | No |
| **destinations** | List | Destination objects | No |

## Contract Management

- **consumers**: List of contract name references
- **providers**: List of contract name references
- **imported_consumers**: List of imported contract references

## PIM Configuration

| Attribute | Type | Range/Values | Default |
|-----------|------|--------------|---------|
| **mtu** | Integer | 1-9300 | 1500 |
| **fast_convergence** | Boolean | true/false | false |
| **strict_rfc** | Boolean | true/false | false |
| **max_multicast_entries** | Integer/Choice | 1-4294967295 or "unlimited" | unlimited |
| **reserved_multicast_entries** | Integer/Choice | 0-4294967295 or "undefined" | undefined |
| **bsr_forward_updates** | Boolean | true/false | false |
| **bsr_listen_updates** | Boolean | true/false | false |
| **auto_rp_forward_updates** | Boolean | true/false | false |
| **auto_rp_listen_updates** | Boolean | true/false | false |
| **asm_sg_expiry** | Integer/Choice | 180-604801 or "default-timeout" | default-timeout |
| **asm_traffic_registry_max_rate** | Integer | 1-65535 | 65535 |
| **asm_traffic_registry_source_ip** | IP | IPv4 address | 0.0.0.0 |

## VXLAN Stretch Configuration

| Attribute | Type | Constraint | Required |
|-----------|------|-----------|----------|
| **border_gateway_set_policy** | String | Policy reference | Yes |
| **normalized_vni** | Integer | 1-16777215 | Yes |
| **import_route_map** | String | Route map reference | No |
| **export_route_map** | String | Route map reference | No |

## Key Notes

- VRF names follow strict alphanumeric/symbol constraints (64-char max)
- Multiple leak configurations support granular prefix control
- BGP/OSPF policies enable sophisticated routing behavior
- PIM multicast settings include ASM, SSM, and RP configurations
- VXLAN stretch requires border gateway set and VNI normalization
