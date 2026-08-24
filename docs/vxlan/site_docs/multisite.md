# VXLAN Multisite Configuration

_Source: https://netascode.cisco.com/docs/data_models/vxlan/multisite/multisite/_
_Fetched: 2026-08-18_

## Overview

The Multisite section documents multi-fabric networking capabilities within the VXLAN data model, enabling coordination across distributed fabric sites.

## Core Structure

**Root Class: `vxlan.multisite`**

Contains primary configuration categories:
- Child fabrics management
- VNI (Virtual Network Identifier) ranges for Layer 2 and Layer 3
- Overlay networking configuration
- Data Center Interconnect (DCI) settings
- ISN (Inter-Site Network) parameters

## Key Configuration Sections

### VNI Range Management
- **Layer 2 VNI**: Default range 30000-49000
- **Layer 3 VNI**: Default range 50000-59000
- Both support values 1-16777214

### Overlay Configuration
Includes:
- VRF (Virtual Routing and Forwarding) definitions
- Network definitions
- Attachment group configurations

### DCI Settings
- Deployment methods: Manual, Centralized, Direct-to-BGWS
- BGP configuration options
- Optional eBGP password encryption
- Subnet management (default: 10.10.1.0/24 with /30 mask)

### ISN Parameters
- BGP ASN specification
- Authentication protocols (MD5, SHA variants)
- NX-API HTTP/HTTPS configuration
- Optional PTP, Netflow, and bootstrap settings

## Key Defaults

| Parameter | Default Value |
|-----------|--------------|
| Anycast gateway MAC | `20:20:00:00:00:aa` |
| VTEP loopback ID | 100 |
| BGW IP tag | 54321 |
| MTU | 9216 bytes |
| L2 VNI range | 30000-49000 |
| L3 VNI range | 50000-59000 |
| DCI subnet | 10.10.1.0/24 with /30 mask |

The documentation supports complex multisite topologies with VRF and network-level distribution across child fabrics.
