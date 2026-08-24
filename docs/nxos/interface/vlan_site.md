# VLAN Interface Configuration - NX-OS Data Model

> Source: https://netascode.cisco.com/docs/data_models/nxos/interface/vlan/
> Retrieved: 2026-08-18

## Overview

VLAN interfaces on NX-OS provide Layer 3 routing capabilities for VLAN segments with support for management access, inter-VLAN routing, and gateway services featuring configurable addressing, VRF membership, and advanced features like fabric forwarding modes.

## Core Structure

### VLAN Interface (vlans)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **id** | Integer | 1–4094 | Yes | — |
| **shutdown** | Boolean | true/false | No | — |
| **autostate** | Boolean | true/false | No | — |
| **bandwidth** | Integer | 1–400,000,000 | No | — |
| **delay** | Integer | 1–16,777,215 | No | — |
| **description** | String | — | No | — |
| **management** | Boolean | true/false | No | — |
| **mac_address** | MAC | — | No | — |
| **medium** | Choice | broadcast, p2p | No | — |
| **mtu** | Integer | 64–9216 | No | — |
| **vrf** | String | — | No | — |
| **fabric_forwarding_mode** | Choice | anycast-gw, proxy-gw | No | — |

## IPv4 Configuration (ip)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **address** | IP | — | No |
| **unnumbered** | String | — | No |
| **forward** | Boolean | true/false | No |
| **directed_broadcast** | Boolean | true/false | No |
| **redirects** | Boolean | true/false | No |
| **unreachables** | Boolean | true/false | No |
| **verify_unicast_source_reachable_via** | Choice | disabled, rx, any, any-allow-default, rx-allow-vni-hosts | No |
| **access_group_in** | String | — | No |
| **access_group_out** | String | — | No |

## IPv6 Configuration (ipv6)

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **address_autoconfig** | Boolean | true/false | No |
| **forward** | Boolean | true/false | No |
| **redirects** | Boolean | true/false | No |
| **verify_unicast_source_reachable_via** | Choice | disabled, rx, any, any-allow-default, rx-allow-vni-hosts | No |

## Routing Protocol Support

The model includes protocol sub-sections for:
- OSPF and OSPFv3
- PIM (multicast)
- IS-IS
- HSRP (redundancy)
- BFD (fault detection)
- ND (Neighbor Discovery)

Each with respective interface-level configuration options.
