<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/interface/vlan/ -->
<!-- Fetched: 2026-08-18 -->

# VLAN Interface Configuration - IOS-XE Data Model

## Overview

VLAN interfaces, also known as Switched Virtual Interfaces (SVIs), provide Layer 3 gateway functionality for VLANs by creating routable interfaces associated with specific VLAN IDs. These interfaces enable inter-VLAN routing, network segmentation, and gateway services with support for IPv4/IPv6 addressing, routing protocols, DHCP relay, ACLs, BFD, and high-availability features like HSRP/VRRP.

---

## Core Schema Structure

### **interfaces.vlans**
Primary container for VLAN interface definitions.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `id` | Integer | 1–4094 | Yes | — |
| `interface_groups` | List (String) | — | No | — |
| `description` | String | — | No | — |
| `shutdown` | Boolean | true/false | No | — |
| `autostate` | Boolean | true/false | No | — |
| `vrf_forwarding` | String | — | No | — |
| `mac_address` | MAC | — | No | — |
| `ipv4` | Object | Nested | No | — |
| `ipv6` | Object | Nested | No | — |
| `bfd` | Object | Nested | No | — |
| `load_interval` | Integer | 30–600 | No | — |
| `mpls` | Object | Nested | No | — |
| `ospf` | Object | Nested | No | — |
| `ospfv3` | Object | Nested | No | — |
| `pim` | Object | Nested | No | — |
| `igmp` | Object | Nested | No | — |

---

## Nested Configuration Objects

### **ipv4**
Layer 3 IPv4 configuration for VLAN interfaces.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `address` | IP | — | No | — |
| `address_mask` | IP | — | No | — |
| `proxy_arp` | Boolean | true/false | No | — |
| `arp_inspection_trust` | Boolean | true/false | No | — |
| `arp_inspection_limit_rate` | Integer | 0–4,294,967,295 | No | — |
| `dhcp_relay_source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel | No | — |
| `dhcp_relay_source_interface_id` | String/Integer | Integer: 0+ | No | — |
| `dhcp_relay_information_option_vpn_id` | Boolean | true/false | No | — |
| `helper_addresses` | List | Nested | No | — |
| `access_group_in` | String | — | No | — |
| `access_group_out` | String | — | No | — |
| `redirects` | Boolean | true/false | No | — |
| `unreachables` | Boolean | true/false | No | — |
| `unnumbered_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel | No | — |
| `unnumbered_interface_id` | String/Integer | Integer: 0+ | No | — |

#### **helper_addresses** (nested under ipv4)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `address` | IP | — | Yes | — |
| `global` | Boolean | true/false | No | — |
| `vrf` | String | — | No | — |

---

### **ipv6**
Layer 3 IPv6 configuration for VLAN interfaces.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `enable` | Boolean | true/false | No | — |
| `addresses` | List | Nested | No | — |
| `link_local_addresses` | List (IP) | — | No | — |
| `address_autoconfig_default` | Boolean | true/false | No | — |
| `address_dhcp` | Boolean | true/false | No | — |
| `mtu` | Integer | 1280–9976 | No | — |
| `nd_ra_suppress_all` | Boolean | true/false | No | — |
| `flow_monitors` | List | Nested | No | — |
| `pim` | Object | Nested | No | — |

#### **addresses** (nested under ipv6)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `prefix` | IP | — | Yes | — |
| `eui_64` | Boolean | true/false | No | — |

#### **flow_monitors** (nested under ipv6)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `name` | String | — | Yes | — |
| `direction` | Choice | input, output | Yes | — |

#### **pim** (nested under ipv6)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `pim` | Boolean | true/false | No | — |
| `bfd` | Boolean | true/false | No | — |
| `bsr_border` | Boolean | true/false | No | — |
| `dr_priority` | Integer | 0–4,294,967,295 | No | — |

---

### **bfd**
Bidirectional Forwarding Detection for fast convergence detection.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `template` | String | — | No | — |
| `enable` | Boolean | true/false | No | — |
| `local_address` | String | — | No | — |
| `interval` | Integer | 50–9999 | No | — |
| `interval_min_rx` | Integer | 50–9999 | No | — |
| `interval_multiplier` | Integer | 3–50 | No | — |
| `echo` | Boolean | true/false | No | — |

---

### **mpls**
Multiprotocol Label Switching support.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `ip` | Boolean | true/false | No | — |
| `mtu` | Integer | — | No | — |

---

### **ospf**
Open Shortest Path First routing protocol configuration.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `cost` | Integer | 1–65,535 | No | — |
| `dead_interval` | Integer | 1–65,535 | No | — |
| `hello_interval` | Integer | 1–65,535 | No | — |
| `mtu_ignore` | Boolean | true/false | No | — |
| `network_type` | Choice | broadcast, non-broadcast, point-to-multipoint, point-to-point | No | — |
| `priority` | Integer | 0–255 | No | — |
| `ttl_security_hops` | Integer | 1–254 | No | — |
| `process_ids` | List | Nested | No | — |
| `message_digest_keys` | List | Nested | No | — |

#### **process_ids** (nested under ospf)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `id` | Integer | — | Yes | — |
| `area` | String/Integer | — | Yes | — |

#### **message_digest_keys** (nested under ospf)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `key_id` | Integer | — | Yes | — |
| `algorithm` | String | — | No | — |
| `key_string` | String | — | Yes | — |

---

### **ospfv3**
OSPFv3 (IPv6) routing protocol configuration.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `network_type` | Choice | broadcast, non-broadcast, point-to-multipoint, point-to-point | No | — |
| `cost` | Integer | 1–65,535 | No | — |

---

### **pim**
Protocol Independent Multicast configuration.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `passive` | Boolean | true/false | No | — |
| `dense_mode` | Boolean | true/false | No | — |
| `sparse_mode` | Boolean | true/false | No | — |
| `sparse_dense_mode` | Boolean | true/false | No | — |
| `bfd` | Boolean | true/false | No | — |
| `border` | Boolean | true/false | No | — |
| `bsr_border` | Boolean | true/false | No | — |
| `dr_priority` | Integer | 0–4,294,967,294 | No | — |

---

### **igmp**
Internet Group Management Protocol configuration.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `version` | Integer | 1–3 | No | — |

---

## Key Attributes Summary

- **VLAN ID Range**: 1–4094 (standard switchable VLAN range)
- **Load Interval**: 30–600 seconds for bandwidth calculation averaging
- **BFD Intervals**: Configurable between 50–9999 milliseconds
- **OSPF Timers**: Flexible dead/hello intervals for tuning convergence
- **PIM DR Priority**: 0–4,294,967,294 (0 = ineligible, higher = preferred)
- **IPv6 MTU**: 1280–9976 bytes
