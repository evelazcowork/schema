<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/spanning_tree/ -->
<!-- Fetched: 2026-08-18 -->

# Spanning Tree Configuration for IOS-XE Devices

## Overview

Spanning Tree Protocol (STP) prevents Layer 2 loops by selectively blocking redundant paths while maintaining network connectivity. The system supports PVST+, Rapid-PVST+, and MST implementations.

## Data Model Structure

### Root Configuration Class

**configuration.spanning_tree**

| Attribute | Type | Values | Required | Default |
|-----------|------|--------|----------|---------|
| `mode` | Choice | `mst`, `pvst`, `rapid-pvst` | No | — |
| `logging` | Boolean | `true`, `false` | No | — |
| `loopguard_default` | Boolean | `true`, `false` | No | — |
| `portfast_default` | Boolean | `true`, `false` | No | — |
| `portfast_bpduguard_default` | Boolean | `true`, `false` | No | — |
| `extend_system_id` | Boolean | `true`, `false` | No | — |
| `mst_instances` | List | `[mst_instances]` | No | — |
| `vlans` | List | `[vlans]` | No | — |

### VLAN Configuration

**spanning_tree.vlans**

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `id` | Integer | 1–4094 | Yes |
| `priority` | Integer | 0–61440 | No |

### MST Instance Configuration

**spanning_tree.mst_instances**

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `id` | Integer | 0–4094 | Yes |
| `vlans` | Object | See VLAN mappings below | No |

**mst_instances.vlans**

| Attribute | Type | Values | Required |
|-----------|------|--------|----------|
| `ids` | List | Integer[1–4094] | No |
| `ranges` | List | `[ranges]` | No |

**mst_instances.vlans.ranges**

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| `from` | Integer | 1–4094 | Yes |
| `to` | Integer | 1–4094 | Yes |

## Key Features

- **Mode Selection**: Choose between PVST+, Rapid-PVST+, or MST protocols
- **Logging**: Track topology changes and root bridge elections
- **Per-VLAN Priority**: Configure bridge priority for individual VLANs (PVST+/Rapid-PVST+)
- **MST Instances**: Map VLANs to MST instances with custom VLAN ranges
- **Global Protections**: Enable PortFast, BPDU Guard, and Loop Guard globally
- **Extended System ID**: Support for extended bridge priority
