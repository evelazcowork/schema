# OSPF Configuration Data Model for NX-OS

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/ospf/
> Retrieved: 2026-08-18

## Overview

The OSPF data model enables configuration of Open Shortest Path First routing on Cisco NX-OS devices. It supports link-state interior gateway protocol that uses Dijkstra's shortest path first algorithm to calculate optimal routes with VRF awareness and hierarchical area-based design.

## Top-Level Structure

### routing.ospf_processes

Container for OSPF process configurations within the routing context.

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | Process identifier | Yes |
| **shutdown** | Boolean | `true`, `false` | No |
| **router_id** | IP Address | IPv4 format | No |
| **bfd** | Boolean | Enable BFD integration | No |
| **log_adjacency_changes** | Choice | `none`, `brief`, `detail` | No |
| **maximum_paths** | Integer | 1–64 | No |
| **default_metric** | Integer | 0–16,777,214 | No |
| **distance** | Integer | 1–255 | No |
| **auto_cost_reference_bandwidth** | Integer | 0–4,294,967,295 | No |
| **auto_cost_reference_bandwidth_unit** | Choice | `mbps`, `gbps` | No |

## Interface-Level OSPF Configuration

Applied to: loopbacks, vlans, ethernets, port_channels

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **process** | String | Process name reference | Yes |
| **area** | IP/Integer | IPv4 or 0–4,294,967,295 | No |
| **cost** | Integer | 0–65,535 | No |
| **network** | Choice | `point-to-point`, `broadcast` | No |
| **priority** | Integer | 0–255 | No |
| **hello_interval** | Integer | 0–65,535 seconds | No |
| **dead_interval** | Integer | 0–65,535 seconds | No |
| **retransmit_interval** | Integer | 1–65,535 seconds | No |
| **transmit_delay** | Integer | 1–450 seconds | No |
| **passive_interface** | Boolean | Disable neighbor formation | No |
| **bfd** | Boolean | Enable BFD on interface | No |
| **authentication** | Choice | `simple`, `md5`, `none` | No |
| **authentication_key** | String | Clear-text password | No |
| **message_digest_key** | String | MD5 password | No |

## Areas Configuration

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **id** | IP/Integer | Area identifier | Yes |
| **type** | Choice | `regular`, `stub`, `nssa` | No |
| **default_cost** | Integer | 0–16,777,215 | No |
| **no_summary** | Boolean | Suppress inter-area routes | No |
| **nssa_translate_type7** | Choice | `always`, `candidate`, `never` | No |

## Redistribution Configuration

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **protocol** | Choice | `static`, `direct`, `bgp`, `isis`, `ospf`, `eigrp`, `rip`, others | Yes |
| **protocol_instance** | String | Instance identifier | No |
| **route_map** | String | Route policy name | No |

## VRF-Specific Configuration

Supports multi-instance OSPF within specific VRFs with identical parameters to global process configuration.
