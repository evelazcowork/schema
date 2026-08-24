# Hyperfabric - Connection

> Source: https://netascode.cisco.com/docs/data_models/hyperfabric/fabric/connection/
> Fetched: 2026-08-18

## Overview

A Connection represents the interconnection between two Ports of two Nodes in a Fabric. Cisco Nexus Hyperfabric uses connections to generate Bill of Materials, cabling plans, and verify correct implementation of connectivity intent.

**GUI Location:** `Fabrics` > `[Fabric]` > `Fabric connections`

## Attributes (`hyperfabric.fabrics.connections`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **local_node** | String | Node identifier | Yes | — |
| **local_port** | String | Port on local node | Yes | — |
| **remote_node** | String | Node identifier | Yes | — |
| **remote_port** | String | Port on remote node | Yes | — |
| **description** | String | — | No | — |
| **pluggable** | String | Module/cable type | No | — |

## Example

```yaml
hyperfabric:
  fabrics:
    - name: My Fabric 01
      connections:
        - description: Leaf01 to Spine01
          local_node: Leaf01
          local_port: Ethernet1_1
          remote_node: Spine01
          remote_port: Ethernet1_1
          pluggable: QDD-400-AOC7M
```

## Notes

- Bidirectional relationships between fabric nodes
- Pluggable field enables specific hardware module or cable type specification
- Essential for topology validation and planning
