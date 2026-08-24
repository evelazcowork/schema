# BGP Configuration Data Model - NX-OS

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/bgp/
> Retrieved: 2026-08-18

## Overview

This data model defines Border Gateway Protocol (BGP) configuration for NX-OS devices. BGP enables routing information exchange between autonomous systems with support for multiple address families including IPv4 unicast, IPv6 unicast, and L2VPN EVPN.

## Core BGP Class Structure

### Primary BGP Configuration (`bgp`)

**Global Settings:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `asn` | Integer | 0-4294967295 | Autonomous System Number |
| `shutdown` | Boolean | true/false | Disable BGP |
| `router_id` | IP Address | IPv4 format | Router identification |
| `router_id_auto` | Boolean | true/false | Auto-derive router ID |

**Policy & Route Control:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `disable_policy_batching` | Boolean | true/false | — |
| `disable_policy_batching_nexthop` | Boolean | true/false | — |
| `disable_policy_batching_ipv4_prefix_list` | String | — | Prefix list reference |
| `disable_policy_batching_ipv6_prefix_list` | String | — | Prefix list reference |
| `fabric_soo` | String | — | Fabric Site of Origin |

**Operational Parameters:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `hold_time` | Integer | 3-3600 seconds | — |
| `keepalive_interval` | Integer | 0-3600 seconds | — |
| `reconnect_interval` | Integer | 1-60 seconds | — |
| `maxas_limit` | Integer | 1-512 hops | — |
| `cluster_id` | IP/Integer | — | Route reflector cluster ID |

**Advanced Features:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `graceful_restart` | Choice | helper, complete | — |
| `graceful_restart_restart_time` | Integer | 1-3600 seconds | — |
| `graceful_restart_stalepath_time` | Integer | 1-3600 seconds | — |
| `enforce_first_as` | Boolean | true/false | — |
| `neighbor_down_fib_accelerate` | Boolean | true/false | — |
| `suppress_fib_pending` | Boolean | true/false | — |
| `log_neighbor_changes` | Boolean | true/false | — |

**Isolation & Segmentation:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `isolate` | Choice | enabled, disabled, include-local, custom | — |
| `isolate_route_map` | String | — | Route map reference |

**MED & Next-hop:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `med_dampening_interval` | Integer | 60-4294967295 seconds | — |
| `nexthop_suppress_default_resolution` | Boolean | true/false | — |

**Route Reflection & Dual RD:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `rd_dual` | Boolean | true/false | — |
| `rd_dual_id` | Integer | 1-65535 | — |

**Path Selection:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `bestpath_limit_always` | Boolean | true/false | — |
| `bestpath_limit` | Integer | 1-3600 seconds | — |
| `bandwidth_reference` | Integer | 0-4294967295 | — |
| `bandwidth_reference_unit` | Choice | mbps, gbps | — |

**Mode:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `mode` | Choice | fabric, external, proxy | — |

**Prefix Peer Control:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `prefix_peer_timeout` | Integer | 0-1200 seconds | — |
| `prefix_peer_wait` | Integer | 0-1200 seconds | — |

**Miscellaneous:**

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `flush_routes` | Boolean | true/false | — |
| `allocate_index` | Integer | 1-8000 | — |

---

## Nested Collections

### peer_templates

Template-based peer configuration for reuse across multiple neighbors:

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `name` | String | — | **Required** - Template identifier |
| `remote_as` | Integer | 0-4294967295 | Peer ASN |
| `description` | String | — | Text description |
| `peer_type` | Choice | fabric-internal, fabric-external, fabric-border-leaf | — |
| `update_source_interface_type` | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | — |
| `update_source_interface_id` | String | — | Interface index |
| `shutdown` | Boolean | true/false | — |
| `bfd` | Boolean | true/false | Bidirectional Forwarding Detection |
| `bfd_multihop` | Boolean | true/false | Multi-hop BFD |
| `ebgp_multihop_ttl` | Integer | 2-255 | — |
| `ttl_security_hops` | Integer | 1-254 | — |
| `password_type` | Choice | 0, 3, line, 6, 7 | Encryption type |
| `password` | String | — | Encrypted/plain password |
| `remove_private_as` | Choice | none, enabled, all, replace-as | — |
| `inherit_peer_session` | String | — | Reference to parent template |
| `address_families` | List | — | Nested AFI/SAFI configurations |

### neighbors

Individual neighbor definitions:

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| `ip` | IP Address | — | Optional if interface-based |
| `interface_type` | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | — |
| `interface_id` | String | — | Interface identifier |
| `remote_as` | Integer/String | 0-4294967295 | Peer ASN |
| `inherit_peer` | String | — | Template reference |
| `local_as` | Integer | — | Local ASN override |
| `local_as_propagation` | Choice | none, no-prepend, replace-as, dual-as | — |
| `dscp` | Integer | 0-63 | DSCP value |
| `dynamic_route_map` | String | — | Route-map reference |
| `egress_engineering` | Boolean | true/false | — |
| `egress_engineering_peer_set` | String | — | — |
| `internal_vpn_client` | Boolean | true/false | — |
| `address_families` | List | — | Nested AFI/SAFI list |

### address_families

Address family configurations (appears at multiple hierarchy levels):
Contains AFI/SAFI-specific settings for IPv4, IPv6, and EVPN.

### vrfs

Virtual Routing and Forwarding instances with their own BGP configurations.

## Key Constraints & Rules

- ASN values: 0-4294967295 range
- Timer values: Most use constrained ranges (seconds)
- Interface types: ethernet, loopback, mgmt, port-channel, vlan, vni
- Remote AS can be string (for AS expressions) or integer
- Password encryption types: 0 (plaintext), 3, 6, 7 (various encrypted formats), or "line"
