# FMC Network Object

_Source: https://netascode.cisco.com/docs/data_models/fmc/objects/network/_
_Fetched: 2026-08-18_

## Overview

Defines network resources in FMC.
Location: `Objects` → `Object Management` → `Network`

## Configuration Structure

### networks (fmc.domains.objects)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.+-]{1,64}$` | Yes | — |
| **prefix** | IP | IPv4 or IPv6 CIDR notation | Yes | — |
| **description** | String | Max 255 characters | No | — |
| **overridable** | Boolean | true/false | No | `false` |
| **overrides** | List | Override definitions | No | — |

### overrides (only when overridable: true)

| Attribute | Type | Constraint | Required |
|-----------|------|-----------|----------|
| **prefix** | IP | IPv4 or IPv6 CIDR notation | Yes |
| **description** | String | Max 255 characters | No |
| **target** | String | Device or domain identifier | Yes |
| **target_type** | Choice | `Device` or `Domain` | Yes |

## Configuration Example

```yaml
fmc:
  domains:
    - name: Global
      objects:
        networks:
          - name: MyNetworkName1
            prefix: 10.10.10.0/24
          - name: MyNetworkName2
            description: My Network 2 Description
            prefix: 10.10.20.0/24
          - name: MyNetworkName1_IPv6
            prefix: 2001:db8:130A::/64
          - name: MyNetworkName2_IPv6
            prefix: 2001:db8:130B::/64
```

## Key Notes

- Both IPv4 and IPv6 prefixes supported in CIDR notation
- Network names: alphanumeric, underscore, period, plus, and hyphen characters only
- `overridable` flag enables domain/device-specific prefix variations
- Descriptions optional but recommended
