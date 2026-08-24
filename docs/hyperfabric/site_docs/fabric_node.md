# Hyperfabric - Node

> Source: https://netascode.cisco.com/docs/data_models/hyperfabric/fabric/node/
> Fetched: 2026-08-18

## Overview

A Node represents a logical device abstraction within a Fabric, enabling configuration separation from physical hardware. This design simplifies replacement operations and allows pre-configuration before device binding.

**GUI Location:** `Fabrics` > `[Fabric Name]`

## Attributes (`hyperfabric.fabrics.nodes`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | Yes | — |
| **model** | Choice | `HF6100-32D`, `HF6100-60L4D` | Yes | — |
| **roles** | List | Choice: `LEAF`, `SPINE` | Yes | — |
| **description** | String | — | No | — |
| **serial_number** | String | — | No | — |
| **location** | String | — | No | — |
| **labels** | List (String) | — | No | — |
| **annotations** | Map | — | No | — |
| **management_port** | Object | See below | No | — |

## Management Port (`hyperfabric.fabrics.nodes.management_port`)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | No | — |
| **description** | String | — | No | — |
| **cloud_urls** | List (String) | URLs | No | — |
| **ipv4_address** | IP | Valid IPv4 | No | — |
| **ipv4_gateway** | IP | Valid IPv4 | No | — |
| **ipv6_address** | IP | Valid IPv6 | No | — |
| **ipv6_gateway** | IP | Valid IPv6 | No | — |
| **dns_addresses** | List (IP) | — | No | — |
| **ntp_addresses** | List (IP) | — | No | — |
| **no_proxy** | List (String) | — | No | — |
| **proxy_address** | String | — | No | — |
| **proxy_username** | String | — | No | — |
| **proxy_password** | String | — | No | — |

## Example

```yaml
hyperfabric:
  fabrics:
    - name: My Fabric 01
      nodes:
        - name: Leaf01
          description: Leaf Switch 01
          model: HF6100-32D
          roles: [LEAF]
          location: sj01-1-101-AAA01
```

## Notes

- Nodes enable pre-configuration before physical device association
- Supported device models limited to two hardware SKUs
- Role assignment supports hybrid LEAF/SPINE configurations
- Management port configuration optional but recommended for OOB access
