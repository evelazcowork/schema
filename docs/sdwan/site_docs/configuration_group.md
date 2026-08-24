# SD-WAN: Configuration Group
_Source: https://netascode.cisco.com/docs/data_models/sdwan/configuration_groups/configuration_group/_
_Date: 2026-08-18_

## Overview
A configuration group represents a logical collection of feature profiles and device assignments within Cisco Catalyst SD-WAN, enabling consistent policy application across devices sharing common characteristics.

## Class: `sdwan.configuration_groups`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `name` | String | Yes | Pattern: `^[^&<>! "]{1,128}$` |
| `description` | String | No | - |
| `cli_profile` | String | No | Pattern: `^[^&<>! "]{1,128}$` |
| `device_tags` | List | No | 0..* |
| `other_profile` | String | No | Pattern: `^[^&<>! "]{1,128}$` |
| `policy_object_profile` | String | No | Pattern: `^[^&<>! "]{1,128}$` |
| `service_profile` | String | No | Pattern: `^[^&<>! "]{1,128}$` |
| `system_profile` | String | **Yes** | Pattern: `^[^&<>! "]{1,128}$` |
| `transport_profile` | String | **Yes** | Pattern: `^[^&<>! "]{1,128}$` |

### `device_tags`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `name` | String | Yes | Pattern: `^[^&<>! "]{1,128}$` |
| `features` | List[String] | No | Each: `^[^&<>! "]{1,128}$` |

## Key Constraints
- **Single-Device Groups**: Require only `system_profile` and `transport_profile`
- **Dual-Device Groups**: Must define exactly two `device_tags` (e.g., primary/secondary)
- **Feature Filtering**: Within dual-device configs, supported feature names limited to routing (BGP/OSPF), LAN/WAN VPN interfaces

## Examples

**Single Device:**
```yaml
sdwan:
  configuration_groups:
    - name: branch_type1
      description: branch with single router
      service_profile: service_with_ospf
      system_profile: system_global
      transport_profile: transport_dual_inet
```

**Dual Device:**
```yaml
sdwan:
  configuration_groups:
    - name: branch_type2
      description: dual router branch
      service_profile: service1
      system_profile: system1
      transport_profile: transport1
      device_tags:
        - name: primary_router
          features: [inet_tloc]
        - name: secondary_router
          features: [mpls_tloc]
```
