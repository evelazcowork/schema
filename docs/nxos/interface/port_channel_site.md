# Port-Channel Interface Configuration - NX-OS

> Source: https://netascode.cisco.com/docs/data_models/nxos/interface/port_channel/
> Retrieved: 2026-08-18

## Overview

Port-channel interfaces aggregate multiple Ethernet links into a single logical interface, providing increased bandwidth, load balancing, and link-level redundancy. They support both Layer 2 and Layer 3 capabilities.

## Core Configuration

### Basic Attributes

| Attribute | Type | Range | Required | Notes |
|-----------|------|-------|----------|-------|
| **id** | Integer | 1–4096 | Yes | Port-channel identifier |
| **shutdown** | Boolean | true/false | No | Administrative state |
| **description** | String | — | No | Interface description |
| **vrf** | String | — | No | Virtual routing/forwarding instance |
| **mtu** | Integer | 576–9216 | No | Maximum transmission unit |

### LACP Configuration

| Attribute | Type | Range | Notes |
|-----------|------|-------|-------|
| **lacp_min_links** | Integer | 1–32 | Minimum member links required |
| **lacp_max_bundle** | Integer | 1–32 | Maximum bundled members |
| **lacp_suspend_individual** | Boolean | — | Suspend individual link behavior |
| **lacp_graceful_convergence** | Boolean | — | Enable graceful convergence |
| **lacp_vpc_convergence** | Boolean | — | vPC convergence support |
| **lacp_mode_delay** | Boolean | — | Delay mode activation |

### Port-Channel Features

| Attribute | Type | Options | Notes |
|-----------|------|---------|-------|
| **port_channel_hash_distribution** | Choice | none, adaptive, fixed | Load distribution method |
| **port_channel_load_defer** | Boolean | — | Deferred load handling |
| **negotiate_auto** | Choice | on, off, 25000 | Auto-negotiation settings |
| **bandwidth** | Integer | 0–3,200,000,000 | Bandwidth value |

### Physical Properties

| Attribute | Type | Options |
|-----------|------|---------|
| **speed** | Choice | auto, 100m, 1g, 10g, 25g, 40g, 50g, 100g, 200g, 400g, 800g, auto variants |
| **duplex** | Choice | auto, full, half |
| **flowcontrol_receive** | Boolean | — |
| **flowcontrol_send** | Boolean | — |

## Layer 2 (Switchport)

Supports access/trunk modes, VLAN assignment, voice VLAN, and monitoring.

## Layer 3 Configuration

- **IP addressing** with secondary addresses
- **IPv6** support
- **DHCP relay** with smart relay options
- **Unicast source verification**

## Routing Protocol Support

- OSPF and OSPFv3
- PIM (multicast)
- IS-IS
- HSRP (redundancy)
- BFD (fault detection)

## Advanced Features

- **Subinterfaces** for VLAN trunking
- **Spanning Tree** configuration
- **Storm control** (broadcast/multicast)
- **QoS service policies**
- **vPC ID** assignment (multi-chassis aggregation)
- **PTP** timing protocol
- **ND and ICMPv6** settings
- **LLDP and CDP** link discovery
