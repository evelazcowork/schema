<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/interface/ethernet/ -->
<!-- Fetched: 2026-08-18 -->

# Ethernet Interface Configuration - IOS-XE Data Model

## Overview

The Ethernet interface class enables configuration of physical network interfaces across various speed tiers (100 Mbps to 400 Gbps) with comprehensive Layer 2 and Layer 3 capabilities including switching, routing, protocol support, and security features.

## Root Container

**interfaces** _(iosxe.devices.configuration)_
- Contains: List of Ethernet interface definitions

## Primary Class: ethernets

### Basic Interface Properties

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `type` | Choice | GigabitEthernet, FastEthernet, Ethernet, Port-channel, FiveGigabitEthernet, TenGigabitEthernet, TwentyFiveGigE, FortyGigabitEthernet, HundredGigE, TwoHundredGigE, FourHundredGigE | Yes | — |
| `id` | String | — | Yes | — |
| `managed` | Boolean | true, false | No | true |
| `interface_groups` | List | String values | No | — |
| `media_type` | Choice | auto-select, rj45, sfp | No | — |
| `bandwidth` | Integer | 1–200,000,000 (kbps) | No | — |
| `mtu` | Integer | 64–18,000 (bytes) | No | — |
| `description` | String | — | No | — |
| `shutdown` | Boolean | true, false | No | — |
| `vrf_forwarding` | String | VRF name | No | — |

### Link Parameters

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `speed` | Choice | 100, 1000, 2500, 5000, 10000, 25000, 40000, 100000, auto (Mbps) | No | — |
| `speed_nonegotiate` | Boolean | true, false | No | — |
| `negotiation_auto` | Boolean | true, false | No | — |
| `media_type` | Choice | auto-select, rj45, sfp | No | — |

### Port-Channel Membership

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `port_channel_id` | Integer | 1–512 | No | — |
| `port_channel_mode` | Choice | active, auto, desirable, on, passive | No | — |

## IPv4 Configuration Class

**ipv4** _(iosxe.devices.configuration.interfaces.ethernets)_

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `address` | IP | Valid IPv4 address | No |
| `address_mask` | IP | Valid subnet mask | No |
| `proxy_arp` | Boolean | true, false | No |
| `arp_inspection_trust` | Boolean | true, false | No |
| `arp_inspection_limit_rate` | Integer | 0–4,294,967,295 (pps) | No |
| `dhcp_snooping_trust` | Boolean | true, false | No |
| `dhcp_relay_source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel | No |
| `dhcp_relay_source_interface_id` | String or Integer | 0+ | No |
| `dhcp_relay_information_option_vpn_id` | Boolean | true, false | No |
| `helper_addresses` | List | DHCP helper IPs | No |
| `access_group_in` | String | ACL name | No |
| `access_group_out` | String | ACL name | No |
| `flow_monitors` | List | Monitor names | No |
| `redirects` | Boolean | true, false | No |
| `unreachables` | Boolean | true, false | No |
| `unnumbered_interface_type` | Choice | Interface types (see DHCP relay) | No |
| `unnumbered_interface_id` | String or Integer | 0+ | No |
| `nat_inside` | Boolean | true, false | No |
| `nat_outside` | Boolean | true, false | No |

## IPv6 Configuration Class

**ipv6** _(iosxe.devices.configuration.interfaces.ethernets)_

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `enable` | Boolean | true, false | No |
| `addresses` | List | IPv6 address objects | No |
| `link_local_addresses` | List | Link-local IPv6 addresses | No |
| `address_autoconfig_default` | Boolean | true, false | No |
| `address_dhcp` | Boolean | true, false | No |
| `mtu` | Integer | 1280–9976 (bytes) | No |
| `nd_ra_suppress_all` | Boolean | true, false | No |
| `flow_monitors` | List | Monitor names | No |
| `pim` | Class | IPv6 PIM configuration | No |

## Protocol Classes

### BFD (Bidirectional Forwarding Detection)

**bfd** _(iosxe.devices.configuration.interfaces.ethernets)_

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `template` | String | Template name | No |
| `enable` | Boolean | true, false | No |
| `local_address` | String | Local IP address | No |
| `interval` | Integer | 50–9999 (milliseconds) | No |
| `interval_min_rx` | Integer | 50–9999 (milliseconds) | No |
| `interval_multiplier` | Integer | 3–50 | No |
| `echo` | Boolean | true, false | No |

### Spanning Tree

**spanning_tree** _(iosxe.devices.configuration.interfaces.ethernets)_

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `portfast` | Boolean | true, false | No |
| `portfast_disable` | Boolean | true, false | No |
| `bpduguard` | Boolean | true, false | No |
| `bpduguard_disable` | Boolean | true, false | No |
| `guard` | Choice | loop, none, root | No |
| `link_type` | Choice | shared, point-to-point | No |
| `portfast_trunk` | Boolean | true, false | No |
| `portfast_edge` | Boolean | true, false | No |

### MPLS

**mpls** _(iosxe.devices.configuration.interfaces.ethernets)_

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `ip` | Boolean | true, false | No |
| `mtu` | Integer | — | No |

### Routing Protocols

**ospf**, **ospfv3**, **pim**, **igmp** classes support respective protocol-specific interface parameters (cost, timers, etc.)

## Management & Monitoring

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `snmp_trap_link_status` | Boolean | true, false | No |
| `logging_event_link_status` | Boolean | true, false | No |
| `device_tracking` | Boolean | true, false | No |
| `device_tracking_attached_policies` | List | Policy names | No |
| `nbar_protocol_discovery` | Boolean | true, false | No |
| `load_interval` | Integer | 30–600 (seconds) | No |
| `arp_timeout` | Integer | 0–2,147,483 (seconds) | No |

## Switching & Access Control

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `switchport` | Class | VLAN/trunk configuration | No |
| `network_access_control` | Class | 802.1X settings | No |
| `encapsulation_dot1q_vlan_id` | Integer | 1–4094 | No |
| `auto_qos` | Class | Auto QoS settings | No |

## Discovery Protocols

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `cdp` | Boolean | true, false | No |
| `cdp_tlv_app` | Boolean | true, false | No |
| `cdp_tlv_location` | Boolean | true, false | No |
| `cdp_tlv_server_location` | Boolean | true, false | No |

## QoS & Policies

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `service_policy_input` | String | Policy name | No |
| `service_policy_output` | String | Policy name | No |

## Source Templates

Allows inheritance of configuration from predefined templates with optional merge capability.
