# NX-OS VRF Configuration Reference

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/vrf/
> Retrieved: 2026-08-18

## Overview

Virtual Routing and Forwarding (VRF) enables network virtualization by creating isolated routing and forwarding instances within a single NX-OS device, supporting multi-tenancy and network segmentation through separate routing tables.

## Core VRF Attributes

| Attribute | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| **name** | String | — | Yes | VRF identifier |
| **description** | String | — | No | Human-readable VRF description |
| **vni** | Integer | Range: 1–16,777,215 | No | VXLAN Network Identifier for L3 overlay |
| **l3vni** | Boolean | true/false | No | Designates VNI as Layer 3 VNI |
| **route_distinguisher** | String | Format: ASN:value | No | Route distinguisher for MPLS/BGP |
| **vpn_id** | String | — | No | VPN identifier |
| **oui** | String | — | No | Organizationally Unique Identifier |
| **auto_discard** | Boolean | true/false | No | Auto-discard feature flag |

## ICMP Source Interface Configuration

| Attribute | Type | Options | Notes |
|-----------|------|---------|-------|
| **icmp_errors_source_interface_type** | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | Interface type for ICMP error sourcing |
| **icmp_errors_source_interface_id** | String/Integer | — | Interface identifier (ID or name) |

## Security Enforcement

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| **security_enforce_tag** | Integer | Range: 0–65,535 | Security group tag enforcement |
| **security_enforce_default** | Choice | deny, permit | Default enforcement policy |

## Address Family Configuration

Each VRF supports multiple address families with independent route target policies:

| Attribute | Type | Constraints | Notes |
|-----------|------|-------------|-------|
| **address_family** | Choice | ipv4-unicast, ipv6-unicast | Required per address family |
| **route_target_both_auto** | Boolean | true/false | Auto-derive import/export targets |
| **route_target_both_auto_evpn** | Boolean | true/false | Auto-derive EVPN targets |
| **route_target_imports** | List[String] | Format: ASN:value | Standard import targets |
| **route_target_exports** | List[String] | Format: ASN:value | Standard export targets |
| **route_target_imports_evpn** | List[String] | Format: ASN:value | EVPN import targets |
| **route_target_exports_evpn** | List[String] | Format: ASN:value | EVPN export targets |
| **import_map** | String | — | Route map for import filtering |
| **export_map** | String | — | Route map for export filtering |

## Configuration Examples

### Basic single-tenant VRF

```yaml
vrfs:
  - name: BLUE
    vni: 11010
    route_distinguisher: "65000:1010"
    address_families:
      - address_family: ipv4-unicast
        route_target_imports: ["65000:11010"]
        route_target_exports: ["65000:11010"]
```

### Dual-stack with EVPN

Multiple address families (IPv4 and IPv6) can coexist, each with independent route target policies for both standard and EVPN scenarios.
