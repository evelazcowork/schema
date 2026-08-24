# VXLAN Topology Switch Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/topology/topology_switch/_
_Fetched: 2026-08-18_

## Overview

Defines how to configure fabric switches in a VXLAN topology — roles, management, and interface configurations.

## topology.switches

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | Yes | — |
| **serial_number** | String | Regex: `^[a-zA-Z0-9_.:-]{1,16}$` | No | — |
| **role** | Choice | spine, leaf, border, border_spine, border_gateway, border_gateway_spine, super_spine, border_super_spine, border_gateway_super_spine, tor, core_router, edge_router | No | — |
| **management** | Object | — | No | — |
| **poap** | Object | — | No | — |
| **routing_loopback_id** | Integer | 0-1023 | No | 0 |
| **vtep_loopback_id** | Integer | 0-1023 | No | 1 |
| **interface_breakouts** | List | — | No | — |
| **interfaces** | List | — | No | — |

## Management Configuration

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **default_gateway_v4** | IP | IPv4 | No | — |
| **default_gateway_v6** | IP | IPv6 | No | — |
| **management_ipv4_address** | IP | IPv4 | No | — |
| **management_ipv6_address** | IP | IPv6 | No | — |
| **subnet_mask_ipv4** | Integer | 8-30 | No | — |
| **subnet_mask_ipv6** | Integer | 16-128 | No | — |
| **username** | String | — | No | — |
| **password** | String | — | No | — |

## POAP (Power-On Auto Provisioning)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **bootstrap** | Boolean | true/false | No | false |
| **preprovision** | Object | — | No | — |
| **discovery_creds** | Boolean | true/false | No | false |
| **discovery_username** | String | — | No | — |
| **discovery_password** | String | — | No | — |

### preprovision

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **serial_number** | String | Regex: `^[a-zA-Z0-9_.:-]{1,16}$` | No |
| **model** | String | — | Yes |
| **version** | String | — | Yes |
| **modulesModel** | List[String] | — | Yes |

## Interface Breakouts

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **module** | Integer | 0-32 | No | 1 |
| **from** | Integer | 0-256 | No | 1 |
| **to** | Integer | 0-256 | No | 1 |
| **map** | Choice | 10g-4x, 25g-4x, 50g-2x, 50g-4x, 100g-2x, 100g-2x-pam4, 100g-4x, 200g-2x | No | 10g-4x |
| **enable_during_bootstrap** | Boolean | true/false | No | false |

## Switch Roles

| Role | Purpose |
|------|---------|
| spine | Spine switch in Clos topology |
| leaf | Leaf/ToR switch |
| border | Border leaf (external connectivity) |
| border_spine | Combined border and spine |
| border_gateway | Multi-site border gateway |
| border_gateway_spine | Combined BGW and spine |
| super_spine | Super-spine in 5-stage Clos |
| tor | Top-of-rack (connected to leaf) |
| core_router | External core router |
| edge_router | External edge router |

## Discovery Methods

1. **Discovering Existing Switches** — switches already in the fabric
2. **POAP** — automatic discovery during bootup
3. **Pre-provisioning** — pre-configuring parameters before deployment
