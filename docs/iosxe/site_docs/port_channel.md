<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/interface/port_channel/ -->
<!-- Fetched: 2026-08-18 -->

# Port Channel Interface Configuration

## Overview

Port Channel interfaces combine multiple physical Ethernet connections into a single logical interface, enabling link aggregation with increased bandwidth, redundancy, and load distribution. They support both Layer 2 switching and Layer 3 routing protocols.

## Core Attributes

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **id** | Integer | Yes | — |
| **description** | String | No | — |
| **shutdown** | Boolean | No | `true`, `false` |
| **vrf_forwarding** | String | No | — |
| **interface_groups** | List[String] | No | — |
| **negotiation_auto** | Boolean | No | `true`, `false` |

## IP Configuration

### IPv4 Settings

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `address` | IP | — | No |
| `address_mask` | IP | — | No |
| `helper_addresses` | List | DHCP relay addresses | No |
| `access_group_in` | String | ACL name | No |
| `access_group_out` | String | ACL name | No |
| `proxy_arp` | Boolean | true/false | No |
| `nat_inside` | Boolean | true/false | No |
| `nat_outside` | Boolean | true/false | No |
| `unnumbered_interface_type` | Choice | Interface types | No |
| `unnumbered_interface_id` | String/Integer | — | No |

### IPv6 Settings

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `enable` | Boolean | true/false | No |
| `addresses` | List | IPv6 addresses with prefix length | No |
| `link_local_addresses` | List | Link-local IPv6 addresses | No |
| `address_autoconfig_default` | Boolean | SLAAC enablement | No |
| `address_dhcp` | Boolean | DHCPv6 enablement | No |
| `mtu` | Integer | 1280–9976 bytes | No |
| `nd_ra_suppress_all` | Boolean | RA suppression | No |

## Advanced Features

### BFD (Bidirectional Forwarding Detection)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `template` | String | Template reference | No |
| `interval` | Integer | 50–9999 ms | No |
| `interval_min_rx` | Integer | 50–9999 ms | No |
| `interval_multiplier` | Integer | 3–50 | No |

### Spanning Tree

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `portfast` | Boolean | true/false | No |
| `bpduguard` | Boolean | true/false | No |
| `portfast_edge` | Boolean | true/false | No |

### OSPF

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `cost` | Integer | 1–65535 | No |
| `dead_interval` | Integer | 1–65535 | No |
| `hello_interval` | Integer | 1–65535 | No |
| `process_ids` | List | Process/area mappings | No |
| `message_digest_keys` | List | Authentication keys | No |

### MPLS

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `ip` | Boolean | true/false | No |
| `mtu` | Integer | — | No |

### Switchport & Subinterfaces

Supported for both Layer 2 trunk/access and subinterface encapsulation configurations.
