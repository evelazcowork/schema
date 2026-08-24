# Meraki Appliance L3 Firewall Rules

_Source: https://netascode.cisco.com/docs/data_models/meraki/networks_appliance/firewall/firewall_l3_firewall_rules/_
_Fetched: 2026-08-18_

## Overview

Layer 3 firewall rules configuration in Meraki appliances provides comprehensive IP-based access control for network traffic.

## Class Hierarchy

### firewall

**Location:** `meraki.domains.organizations.networks.appliance`

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `l3_firewall_rules` | Class | `[l3_firewall_rules]` | No | — |

### l3_firewall_rules

**Location:** `meraki.domains.organizations.networks.appliance.firewall`

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `rules` | List | `[rules]` | No | — |
| `syslog_default_rule` | Boolean | `true`, `false` | No | — |

### rules (within l3_firewall_rules)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `comment` | String | Min: 1, Max: 127 chars | No | — |
| `policy` | Choice | `allow`, `deny` | **Yes** | — |
| `protocol` | Choice | `any`, `icmp`, `icmp6`, `tcp`, `udp` | **Yes** | — |
| `source_port` | Any | Integer [0–65535] OR String (port range) | No | — |
| `source_cidr` | String | IPv4/IPv6 CIDR regex; comma-separated | No | — |
| `destination_port` | Any | Integer [0–65535] OR String (port range) | No | — |
| `destination_cidr` | String | IPv4/IPv6 CIDR regex; comma-separated | No | — |
| `source_policy_objects` | List | String [1–127 chars each] | No | — |
| `source_policy_object_groups` | List | String [1–127 chars each] | No | — |
| `destination_policy_objects` | List | String [1–127 chars each] | No | — |
| `destination_policy_object_groups` | List | String [1–127 chars each] | No | — |
| `source_vlans` | List | `[source_vlans]` | No | — |
| `destination_vlans` | List | `[destination_vlans]` | No | — |
| `syslog` | Boolean | `true`, `false` | No | — |

### source_vlans / destination_vlans

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `vlan_id` | Any | Integer [1–4094] OR String (VLAN range) | **Yes** | — |
| `ipv4_offset` | Integer | Min: 1, Max: 254 | No | — |
| `ipv6_offset` | IP | IPv6 address format | No | — |

## Key Notes

- **VLAN Addressing:** Use `source_vlans`/`destination_vlans` for VLAN-based sources; omitting both offsets creates wildcard match (e.g., `VLAN(10).*`)
- **CIDR Notation:** The `source_cidr` and `destination_cidr` fields accept comma-separated lists
- **Policy Objects:** Named objects and groups can be referenced alongside or instead of CIDR addresses
- **Logging:** Optional `syslog` flag per rule; `syslog_default_rule` applies to default deny action
