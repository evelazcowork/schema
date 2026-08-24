# Spanning Tree Protocol (STP) Configuration - NX-OS

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/spanning_tree/
> Retrieved: 2026-08-18

## Overview

Spanning Tree Protocol (STP) configuration prevents Layer 2 loops and provides redundant path management on NX-OS devices, supporting PVST+ (per-VLAN spanning tree) and MST (Multiple Spanning Tree) modes.

## Global Configuration Attributes

### spanning_tree _(nxos.devices.configuration)_

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `mode` | Choice | `mst`, `rapid-pvst` | No | — |
| `pathcost_method` | Choice | `auto`, `short`, `long` | No | — |
| `bridge_assurance` | Boolean | `true`, `false` | No | — |
| `loopguard` | Boolean | `true`, `false` | No | — |
| `fcoe` | Boolean | `true`, `false` | No | — |
| `lc_issu` | Choice | `disruptive`, `non-disruptive`, `auto` | No | — |
| `l2gateway_stp_domain_id` | Integer | min: 0, max: 200,000,000 | No | — |
| `port_type_edge_default` | Boolean | `true`, `false` | No | — |
| `port_type_edge_bpdufilter_default` | Boolean | `true`, `false` | No | — |
| `port_type_edge_bpduguard_default` | Boolean | `true`, `false` | No | — |
| `vlans` | List | `[vlans]` | No | — |

## Per-VLAN Configuration

### vlans _(nxos.devices.configuration.spanning_tree.vlans)_

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `vlans` | Class | VLAN selection (ids/ranges) | Yes | — |
| `priority` | Integer | min: 0, max: 61,440 | No | — |
| `root` | Choice | `primary`, `secondary` | No | — |
| `diameter` | Integer | min: 2, max: 7 | No | — |
| `forward_time` | Integer | min: 4, max: 30 seconds | No | — |
| `hello_time` | Integer | min: 1, max: 10 seconds | No | — |
| `max_age` | Integer | min: 6, max: 40 seconds | No | — |

## Interface-Level Configuration

### spanning_tree _(ethernets/port_channels)_

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `port_type` | Choice | `edge`, `network`, `normal` | No | — |
| `bpduguard` | Boolean | `true`, `false` | No | — |
| `bpdufilter` | Boolean | `true`, `false` | No | — |
| `guard` | Choice | `root`, `loop`, `none` | No | — |
| `cost` | Integer | min: 0, max: 200,000,000 | No | — |
| `port_priority` | Integer | min: 0, max: 224 | No | — |
| `link_type` | Choice | `auto`, `point-to-point`, `shared` | No | — |
| `mst_pre_standard` | Boolean | `true`, `false` | No | — |
| `mst_simulate_pvst` | Boolean | `true`, `false` | No | — |

## Key Features

- **Loop prevention**: BPDU guard and filter mechanisms
- **Root bridge control**: Primary/secondary designation per VLAN
- **MST interoperability**: Pre-standard and PVST simulation modes
- **Guard modes**: Root guard and loop guard options
- **Port classification**: Edge, network, and normal port types
