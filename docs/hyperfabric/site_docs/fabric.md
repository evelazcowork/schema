# Hyperfabric - Fabric

> Source: https://netascode.cisco.com/docs/data_models/hyperfabric/fabric/fabric/
> Fetched: 2026-08-18

## Overview

A Fabric represents a collection of Nodes, Connections that represents the interconnections between the Nodes, the configuration of the Ports of the Nodes and the logical constructs deployed across the Fabric such as VRFs, logical networks named VNIs and other services.

**GUI Location:** `Fabrics`
**Status:** Not yet released

## Attributes (`hyperfabric.fabrics`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | Yes | — |
| **topology** | Choice | `MESH`, `SPINE_LEAF` | No | `MESH` |
| **description** | String | — | No | — |
| **address** | String | — | No | — |
| **city** | String | — | No | — |
| **country** | String | — | No | — |
| **location** | String | — | No | — |
| **labels** | List (String) | — | No | — |
| **annotations** | Map | — | No | — |

## Example

```yaml
hyperfabric:
  fabrics:
    - name: My Fabric 01
      description: My first HyperFabric
      address: 170 West Tasman Dr.
      city: San Jose
      country: USA
      location: sj01-1-101-AAA01
```

## Notes

- The **topology** attribute determines the interconnection pattern, defaulting to mesh
- Geographical attributes (address, city, country, location) support site identification
- **labels** and **annotations** provide flexible metadata
