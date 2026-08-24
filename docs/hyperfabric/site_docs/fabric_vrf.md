# Hyperfabric - VRF

> Source: https://netascode.cisco.com/docs/data_models/hyperfabric/fabric/vrf/
> Fetched: 2026-08-18

## Overview

A VRF implements virtual routing and forwarding across fabric nodes, enabling VRF-lite functionality and multiple routing tables on individual devices. VRFs can associate with multiple VNIs configured through Anycast Gateway SVIs.

**GUI Location:** `Fabrics` > `[Fabric Name]` > `Route tables (VRF)`
**Status:** Not yet released

## Attributes (`hyperfabric.fabrics.vrfs`)

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| **name** | String | Yes | — | VRF identifier |
| **description** | String | No | — | Human-readable context |
| **asn** | Integer | No | — | Autonomous System Number for routing |
| **vni** | Integer | No | — | Virtual Network Identifier association |
| **labels** | List (String) | No | — | Metadata tags |
| **annotations** | Map | No | — | Custom key-value metadata |

## Example

```yaml
hyperfabric:
  fabrics:
    - name: My Fabric 01
      vrfs:
        - name: ABC
          description: My first VRF
          asn: 65002
          vni: 170
```

## Notes

- VRF configuration integrates with fabric topology and node deployments
- Multiple VNIs can reference a single VRF through Anycast Gateway configurations
