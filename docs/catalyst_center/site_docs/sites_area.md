# Catalyst Center: Sites - Area
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/sites/area/_
_Date: 2026-08-18_

## Overview
Areas represent the top-level organizational containers in the Catalyst Center site hierarchy. They function as geographic or logical groupings that contain buildings and subordinate areas.

## Class: `sites.areas`

| Attribute | Type | Required | Default | Notes |
|-----------|------|----------|---------|-------|
| **name** | String | Yes | — | Unique area identifier |
| **parent_name** | String | No | `Global` | Hierarchical parent reference |
| **cli_credentials** | String | No | — | Device CLI access credentials |
| **snmpv3_credentials** | String | No | — | SNMPv3 authentication credentials |
| **snmpv2_read_credentials** | String | No | — | SNMPv2 read-only credentials |
| **snmpv2_write_credentials** | String | No | — | SNMPv2 read-write credentials |
| **https_read_credentials** | String | No | — | HTTPS/API read access |
| **https_write_credentials** | String | No | — | HTTPS/API write access |
| **network_settings** | Class | No | — | Regional network configuration |
| **ip_pools_reservations** | List[String] | No | — | Reserved IP pools for subareas |

### network_settings

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| **aaa_servers** | String | No | AAA server group reference |
| **network** | String | No | Network settings profile |
| **telemetry** | String | No | Telemetry configuration profile |

## Key Constraints
- **Hierarchy**: Parent must exist prior to child area creation
- **Inheritance**: Credentials and network settings cascade to child sites unless overridden
- **Applicability**: Supports both SDA fabric and non-fabric deployments
