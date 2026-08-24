# NDO Data Model Overview

_Source: https://netascode.cisco.com/docs/data_models/ndo/overview/_
_Fetched: 2026-08-18_

## Structure

NDO configuration is organized into five primary sections:

| Section | Purpose |
|---------|---------|
| `system` | System-level configuration management (e.g., banners) |
| `sites` | Enable and register sites in NDO |
| `site_connectivity` | Multi-Site connectivity configuration |
| `tenants` | Tenant configuration using NDO |
| `schemas` | Schema and template-level configurations (VRFs, Bridge Domains) |

## IPv6 Addresses

- NDO normalizes IPv6 addresses per RFC 5952 standards
- Users should apply the same format in YAML files to prevent configuration drift

## Additional Resources

- References Nexus Dashboard Developer Documentation (version 3.1.1)
- Directs users to Cisco developer portal for functional NDO information
