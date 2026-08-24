# FMC Data Model Overview

_Source: https://netascode.cisco.com/docs/data_models/fmc/overview/_
_Fetched: 2026-08-18_

## Configuration Sections

| Section | Purpose |
|---------|---------|
| **NAC Configuration** | Controls how the NAC solution operates (e.g., enabling bulk operations) |
| **Existing Configuration** | References pre-configured FMC objects (HTTP/SSH ports, any-ipv4 networks) |
| **System** | System-level settings (smart licensing, deployment, policy assignment) |
| **Domains** | Domain-specific configurations |
| **Devices** | Device-level settings (standalone, cluster deployments, interfaces, routing, HA, VRF) |
| **Objects** | Reusable configuration elements (networks, security zones, certificates, ACLs, route maps) |
| **Policies** | Policy-level configurations (access control, intrusion, prefilter policies) |
| **VPNs** | VPN configurations (remote access, site-to-site) |
| **Integrations** | External system integrations (AD/LDAP, local realms) |

## Key Features

FMC supports extensive object types including network objects, security zones, certificates, geolocation data, and policy management across multiple domains.
