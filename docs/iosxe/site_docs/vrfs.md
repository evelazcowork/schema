<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/vrf/ -->
<!-- Fetched: 2026-08-18 -->

# VRF Configuration Reference for IOS-XE

## Overview

Virtual Routing and Forwarding (VRF) creates isolated routing and forwarding instances within a single physical device, enabling network segmentation, multi-tenancy, and MPLS Layer 3 VPN support.

## Complete Attribute Structure

### Root Level: `configuration.vrfs`

| Attribute | Type | Required | Constraints | Default | Notes |
|-----------|------|----------|-------------|---------|-------|
| `name` | String | Yes | — | — | VRF instance identifier |
| `description` | String | No | — | — | Documentation field |
| `route_distinguisher` | String | No | Format: `ASN:value` or `IP:value` | — | Uniquely identifies routes in MPLS VPN domain |
| `vpn_id` | String | No | Regex: `^[0-9a-fA-F]{1,6}:[0-9a-fA-F]{1,8}$` | — | VPN identifier for interoperability |
| `address_family_ipv4` | Object | No | — | — | IPv4 routing configuration |
| `address_family_ipv6` | Object | No | — | — | IPv6 routing configuration |

### Address Family IPv4: `address_family_ipv4`

| Attribute | Type | Required | Constraints | Default | Notes |
|-----------|------|----------|-------------|---------|-------|
| `enable` | Boolean | No | `true` or `false` | — | Activates IPv4 address family |
| `import_route_targets` | List[String] | No | — | — | Standard RT import values |
| `import_route_targets_stitching` | List[String] | No | — | — | Stitching-specific import RTs |
| `export_route_targets` | List[String] | No | — | — | Standard RT export values |
| `export_route_targets_stitching` | List[String] | No | — | — | Stitching-specific export RTs |
| `route_replicate` | List[Object] | No | — | — | Route leaking configuration |

### Address Family IPv6: `address_family_ipv6`

| Attribute | Type | Required | Constraints | Default | Notes |
|-----------|------|----------|-------------|---------|-------|
| `enable` | Boolean | No | `true` or `false` | — | Activates IPv6 address family |
| `import_route_targets` | List[String] | No | — | — | Standard RT import values |
| `import_route_targets_stitching` | List[String] | No | — | — | Stitching-specific import RTs |
| `export_route_targets` | List[String] | No | — | — | Standard RT export values |
| `export_route_targets_stitching` | List[String] | No | — | — | Stitching-specific export RTs |

### Route Replication: `route_replicate`

| Attribute | Type | Required | Constraints | Default | Notes |
|-----------|------|----------|-------------|---------|-------|
| `name` | String | Yes | — | — | Source VRF name (e.g., "global") |
| `route_map` | String | No | — | — | Optional filtering policy |

## Key Concepts

- **Route Targets:** Control which routes are imported/exported between VRFs; stitching variants support specialized MPLS configurations
- **Route Replication:** Enables selective route leaking to other VRFs with optional route-map filtering
- **Address Families:** Support separate IPv4 and IPv6 routing policies within a single VRF instance
