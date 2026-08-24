# VXLAN Underlay BGP Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/underlay/underlay_bgp/_
_Fetched: 2026-08-18_

## Overview

BGP configuration for the VXLAN underlay network.

## Data Model

### bgp (vxlan.underlay)

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| **authentication_enable** | Boolean | true/false | No | `false` |
| **authentication_key_type** | Choice | `3`, `7` | No | `3` |
| **authentication_key** | String | — | No | — |
| **max_paths** | Integer | 1–64 | No | `4` |

## Configuration Example

```yaml
vxlan:
  underlay:
    bgp:
      authentication_enable: true
      authentication_key_type: 3
      authentication_key: 014903c077689077e5b4548432c3d91d
      max_paths: 4
```

## Attribute Descriptions

- **authentication_enable**: Activates BGP authentication for secure peer communication
- **authentication_key_type**: Encryption type (3 = MD5, 7 = proprietary)
- **authentication_key**: The authentication credential value
- **max_paths**: Equal-cost paths for load balancing (1-64)
