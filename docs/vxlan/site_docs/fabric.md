# VXLAN Fabric Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/fabric/fabric/_
_Fetched: 2026-08-18_

## Overview

The Fabric component defines the foundational VXLAN deployment architecture type and naming conventions.

## Data Model Structure

### vxlan.fabric

| Attribute | Type | Constraints | Required | Default | Notes |
|-----------|------|-------------|----------|---------|-------|
| **name** | String | Pattern: `^[a-zA-Z][a-zA-Z0-9_-]{0,63}$` | Yes | — | Fabric identifier; must start with letter, 1-64 chars total |
| **type** | Choice | `VXLAN_EVPN`, `MSD`, `MCFG`, `ISN`, `External`, `eBGP_VXLAN` | Yes | — | Specifies deployment architecture model |

## Supported Fabric Types

| Type | Purpose |
|------|---------|
| **VXLAN_EVPN** | Data center VXLAN deployment with Nexus 9000 switches |
| **MSD** | Multi-Site Domain aggregating multiple VXLAN EVPN fabrics |
| **ISN** | Multi-Site External Network for Border Gateway connectivity |
| **External** | Core/Edge router deployments with Nexus devices |
| **eBGP_VXLAN** | VXLAN EVPN fabric using eBGP underlay |
| **MCFG** | Multi-Cluster Fabric Group across Nexus Dashboard instances |

## Configuration Example

```yaml
vxlan:
  fabric:
    name: nac-ndfc
    type: VXLAN_EVPN
  global:
    bgp_asn: "65000.1"  # Must use quotes
    route_reflectors: 2
    anycast_gateway_mac: de:ad:be:ef:fe:ed
    enable_nxapi_http: false
```

## Key Notes

- BGP ASN values require string quotation (e.g., `"65000.1"`)
- Legacy `vxlan.global.name` and `vxlan.global.fabric` keys remain supported but are deprecated
