# Catalyst Center: Sites - Building
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/sites/building/_
_Date: 2026-08-18_

## Overview
Buildings represent physical locations within the site hierarchy, nested under Areas. They define geographic coordinates, address details, and can carry device credentials, network settings, and IP pool reservations inherited by their Floors.

## Class: `sites.buildings`

| Attribute | Type | Required | Default | Notes |
|-----------|------|----------|---------|-------|
| **name** | String | Yes | — | Building identifier |
| **parent_name** | String | No | — | Parent area reference |
| **cli_credentials** | String | No | — | Device CLI access credentials |
| **snmpv3_credentials** | String | No | — | SNMPv3 authentication credentials |
| **snmpv2_read_credentials** | String | No | — | SNMPv2 read-only credentials |
| **snmpv2_write_credentials** | String | No | — | SNMPv2 read-write credentials |
| **https_read_credentials** | String | No | — | HTTPS/API read access |
| **https_write_credentials** | String | No | — | HTTPS/API write access |
| **network_settings** | Class | No | — | Network configuration |
| **latitude** | Number | No | — | Geographic coordinate |
| **longitude** | Number | No | — | Geographic coordinate |
| **address** | String | No | — | Street address |
| **country** | String | No | — | Country identifier |
| **ip_pools_reservations** | List[String] | No | — | Reserved IP pools |

### network_settings

| Attribute | Type | Required | Default |
|-----------|------|----------|---------|
| **aaa_servers** | String | No | — |
| **network** | String | No | — |
| **telemetry** | String | No | — |

## Key Notes
- Parent container must reference an existing area via `parent_name`
- Credentials cascade to child floors
- Coordinates support geographic mapping functionality
- Applicable to both SDA fabric and non-fabric deployments
