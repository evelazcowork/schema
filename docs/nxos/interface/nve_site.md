# NVE Interface Configuration Reference

> Source: https://netascode.cisco.com/docs/data_models/nxos/interface/nve/
> Retrieved: 2026-08-18

## Overview

Network Virtualization Edge (NVE) interfaces function as VXLAN tunnel endpoints on NX-OS devices. They handle encapsulation and decapsulation of overlay traffic in data center fabric deployments.

## Core Configuration Parameters

### Basic Interface Settings

| Parameter | Type | Values | Required | Notes |
|-----------|------|--------|----------|-------|
| shutdown | Boolean | true, false | No | Administrative state |
| description | String | — | No | Interface description |

### Source and Routing Configuration

| Parameter | Type | Constraints | Required |
|-----------|------|-------------|----------|
| source_interface_type | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | No |
| source_interface_id | String/Integer | 0+ | No |
| source_interface_hold_down_time | Integer | 1-1500 seconds | No |
| multicast_routing_source_interface_type | Choice | Same as source | No |
| multicast_routing_source_interface_id | String/Integer | 0+ | No |
| host_reachability_protocol | Choice | flood-and-learn, bgp, controller, openflow, openflow-ir | No |

### VXLAN Overlay Features

| Parameter | Type | Notes |
|-----------|------|-------|
| advertise_virtual_rmac | Boolean | Enables RMAC advertisement for L3 routing |
| virtual_rmac | String | MAC address format |
| suppress_arp | Boolean | Global ARP suppression |
| suppress_nd | Boolean | Global ND suppression |
| suppress_mac_route | Boolean | MAC route suppression |

### Multicast Configuration

| Parameter | Type | Purpose |
|-----------|------|---------|
| global_mcast_group_l2 | IP | L2 VNI multicast group |
| global_mcast_group_l3 | IP | L3 VNI multicast group |
| global_ingress_replication_protocol_bgp | Boolean | Enable BGP replication |

### Multisite/DCI Features

| Parameter | Type | Details |
|-----------|------|---------|
| multisite_border_gateway_interface_type | Choice | Interface type for DCI |
| multisite_border_gateway_interface_id | String/Integer | Interface identifier |
| multisite_virtual_rmac | String | Virtual RMAC for multisite |
| anycast_source_interface_type | Choice | vPC VTEP redundancy interface |
| anycast_source_interface_id | String/Integer | Redundancy interface ID |

## Per-VNI Configuration

Each VNI supports:

| Parameter | Type | Constraints | Purpose |
|-----------|------|-------------|---------|
| vni | Integer | 1-16777215 | **Required** - VNI identifier |
| associate_vrf | Boolean | — | Maps L3 VNI to VRF |
| mcast_group | IP | — | Per-VNI multicast group |
| ingress_replication_protocol | Choice | bgp, static, unknown | Overlay replication method |
| multisite_ingress_replication | Choice | enable, disable, optimized | DCI replication mode |
| multisite_mcast_group | IP | — | Multisite multicast group |
| spine_anycast_gateway | Boolean | — | Anycast gateway support |
| suppress_arp | Boolean | — | Per-VNI ARP suppression |

## Timing Parameters

| Parameter | Range | Purpose |
|-----------|-------|---------|
| fabric_ready_time | 0-1200 seconds | Fabric convergence timing |
| source_interface_hold_down_time | 1-1500 seconds | Source interface stability |

## Configuration Examples

**Basic VTEP with BGP:** Configure loopback as source, enable BGP host reachability, and L2/L3 VNI mappings.

**Multisite DCI:** Add border gateway interface, multisite RMAC, and DCI-specific VNI parameters.

**High Availability:** Use anycast bundled interface with vPC for redundant VTEP functionality.
