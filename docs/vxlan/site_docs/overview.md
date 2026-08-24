# VXLAN Data Model Overview

_Source: https://netascode.cisco.com/docs/data_models/vxlan/overview/_
_Fetched: 2026-08-18_

## Page Structure

This is the **Overview** page for the VXLAN data model within the Network as Code documentation system.

## Main Sections

The VXLAN EVPN fabric configuration is organized into **7 primary sections**:

| Section | Purpose |
|---------|---------|
| `fabric` | Configure fabric name and fabric type |
| `multisite` | Multisite (MSD) and child fabric configuration |
| `global` | Fabric-wide configuration such as underlay protocol |
| `topology` | Switch-specific configuration and link definitions |
| `underlay` | Underlay protocol configuration |
| `overlay` | Layer 2 and Layer 3 overlay service configuration |
| `overlay_extensions` | VRF-Lite and route control configuration |
| `policy` | Policy configuration |

## Available Subsections

The navigation menu shows detailed subsections under each category, including:
- **Interface types** (Ethernet, Port-Channel, Loopback, etc.)
- **Underlay protocols** (BGP, OSPF, ISIS, BFD, Multicast, IPv4/IPv6)
- **Route control** (ACLs, prefix lists, route maps, community lists)
- **Topology elements** (switches, fabric links, vPC peers, edge connections)

## Note on Documentation

This overview page links to the official "Cisco Nexus 9000 Series NX-OS VXLAN Configuration Guide" for functional context about VXLAN EVPN architecture and use cases.
