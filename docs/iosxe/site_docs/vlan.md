<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/vlan/ -->
<!-- Fetched: 2026-08-18 -->

# VLAN Configuration Reference

## Overview

Virtual Local Area Networks (VLANs) enable logical network segmentation within physical infrastructure. The IOS-XE implementation supports advanced features including private VLANs, EVPN integration, VXLAN mapping, access control, filtering, and remote monitoring.

## Class Hierarchy

### configuration.vlan

Top-level VLAN configuration container.

**Child Elements:**
- `access_maps`: VLAN access control lists
- `vlans`: Individual VLAN definitions
- `filters`: Traffic management filters
- `groups`: VLAN groupings

## Detailed Attributes

### VLANs (vlans)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **id** | Integer | 1–4094 | Yes | — |
| **name** | String | — | No | — |
| **shutdown** | Boolean | true/false | No | — |
| **vni** | Integer | 4096–16777215 | No | — |
| **access_vfi** | String | — | No | — |
| **evpn_instance** | Integer | 1–65535 | No | — |
| **evpn_instance_vni** | Integer | 4096–16777215 | No | — |
| **remote_span** | Boolean | true/false | No | — |
| **private_vlan_primary** | Boolean | true/false | No | — |
| **private_vlan_association** | String | — | No | — |
| **private_vlan_community** | Boolean | true/false | No | — |
| **private_vlan_isolated** | Boolean | true/false | No | — |

**Note:** Private VLAN associations require the target VLAN to exist prior to configuration or require two deployment passes.

### Access Maps (access_maps)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | — | Yes | — |
| **sequence** | Integer | 0–65535 | Yes | — |
| **action** | Choice | forward/drop | No | — |
| **match_ipv4_addresses** | List[String] | — | No | — |
| **match_ipv6_addresses** | List[String] | — | No | — |

### Filters (filters)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | — | Yes | — |
| **vlan_lists** | List[Integer] | — | No | — |

### Groups (groups)

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | — | Yes | — |
| **vlan_lists** | List[Integer] | — | No | — |

## Key Features

- **Private VLAN Types:** Community, isolated, and primary configurations for enhanced isolation
- **EVPN/VXLAN:** Support for overlay networking via instance numbers and VNI mapping
- **Access Control:** VLAN access maps with IPv4/IPv6 matching
- **Remote SPAN:** Enable traffic monitoring across VLANs
- **Grouping:** Simplify management through VLAN collections
