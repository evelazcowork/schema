# IOS-XR Router OSPF Configuration

_Source: https://netascode.cisco.com/docs/data_models/iosxr/device/router_ospf/_
_Fetched: 2026-08-18_

## Overview

OSPF configuration for IOS-XR devices. Link-state IGP using Dijkstra's algorithm.

## Core Structure

```
routing
└── ospf_processes (list)
    ├── Process Configuration
    ├── Areas
    ├── VRFs
    └── Interface Settings
```

## Primary OSPF Process Attributes

### Identity & Router Settings
- **id** (String, Required): OSPF process identifier
- **router_id** (IP, Optional): Router identifier

### Interface Timers & Behavior

| Attribute | Type | Range |
|-----------|------|-------|
| `hello_interval` | Integer | 1-65535 |
| `dead_interval` | Integer | 1-65535 |
| `retransmit_interval` | Integer | 1-65535 |
| `transmit_delay` | Integer | 1-65535 |
| `priority` | Integer | 0-255 |
| `cost` | Integer | 1-65535 |

### Interface Features

| Attribute | Options |
|-----------|---------|
| `flood_reduction` | enable, disable |
| `demand_circuit` | enable, disable |
| `mtu_ignore` | enable, disable |
| `database_filter_all_out` | enable, disable |
| `passive` | enable, disable |

### MPLS Integration
- `mpls_traffic_eng_router_id` (IP)
- `mpls_traffic_eng_multicast_intact` (Boolean)
- `mpls_ldp_sync` (Choice: enable)
- `mpls_ldp_auto_config` (Boolean)

## Redistribution (Connected, Static, BGP, ISIS)

Each redistribution type supports:
- `tag` (Integer: 0-4294967295)
- `metric` (Integer: 1-16777214)
- `metric_type` (Integer: 1-2)
- `metric_use_rib_metric` (Boolean)
- `route_policy` (String)
- `lsa_type_summary` (Boolean)
- `nssa_only` (Boolean)

## BFD Configuration
- `bfd_fast_detect` (Choice: enable, strict-mode)
- `bfd_minimum_interval` (Integer: 3-30000 ms)
- `bfd_multiplier` (Integer: 2-50)

## Default Information
- `default_information_originate` (Boolean)
- `default_information_originate_always` (Boolean)
- `default_information_originate_metric` (Integer: 1-16777214)
- `default_information_originate_metric_type` (Integer: 1-2)

## Distance
- `distance_ospf_intra_area` (Integer: 1-255)
- `distance_ospf_inter_area` (Integer: 1-255)
- `distance_ospf_external` (Integer: 1-255)

## Auto-Cost
- `auto_cost_reference_bandwidth` (Integer: 1-2147483647)
- `auto_cost_disable` (Boolean)

## LSA Management
- `max_lsa` (Integer: 1-4294967294)
- `max_lsa_threshold` (Integer: 1-100, percentage)
- `max_lsa_warning_only` (Boolean)

## Address Family IPv4
- `maximum_paths` (Integer: 1-64)
- `maximum_redistributed_prefixes` (Integer: 1-4294967295)

## Graceful Restart (NSF)
- `nsf_interval` (Integer: 90-3600)
- `nsf_lifetime` (Integer: 90-1800)
- `nsf_cisco` / `nsf_ietf` (Boolean)

## Security
- `security_ttl` (Choice: enable)
- `security_ttl_hops` (Integer: 1-254)
- `packet_size` (Integer: 576-10000)
