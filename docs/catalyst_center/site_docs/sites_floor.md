# Catalyst Center: Sites - Floor
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/sites/floor/_
_Date: 2026-08-18_

## Overview
Floors represent the lowest hierarchical level in Catalyst Center site management, nested under Buildings. They define physical space characteristics and wireless planning parameters.

## Class: `sites.floors`

| Attribute | Type | Required | Default | Constraints |
|-----------|------|----------|---------|-------------|
| **name** | String | Yes | — | — |
| **floor_number** | Integer | No | — | — |
| **height** | Number | No | `3` | — |
| **length** | Number | No | `30` | — |
| **width** | Number | No | `30` | — |
| **rf_model** | Choice | No | `Cubes And Walled Offices` | `Cubes And Walled Offices`, `Drywall Office Only`, `Indoor High Ceiling`, `Outdoor Open Space`, `Free Space` |
| **units_of_measure** | Choice | No | `feet` | `feet`, `meters` |
| **image_path** | String | No | — | Local file path (PNG, JPEG, PDF) |
| **planned_access_points** | List | No | — | See below |
| **parent_name** | String | No | — | Building hierarchy path |
| **cli_credentials** | String | No | — | Reference to credential profile |
| **snmpv3_credentials** | String | No | — | — |
| **snmpv2_read_credentials** | String | No | — | — |
| **snmpv2_write_credentials** | String | No | — | — |
| **https_read_credentials** | String | No | — | — |
| **https_write_credentials** | String | No | — | — |
| **network_settings** | Class | No | — | — |
| **ip_pools_reservations** | List | No | — | — |

### planned_access_points

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| **name** | String | Yes | AP identifier |
| **ap_type** | String | Yes | AP model/type |
| **position_x** | Number | Yes | Spatial coordinate |
| **position_y** | Number | Yes | Spatial coordinate |
| **position_z** | Number | No | Spatial coordinate |
| **mac_address** | String | No | — |
| **radios** | List | Yes | See below |

### radios

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **band** | Choice | Yes | `2.4`, `5`, `6` |
| **channel** | Integer | No | — |
| **tx_power** | Integer | No | — |
| **antenna_name** | String | No | — |
| **antenna_azimuth** | Integer | No | Angular degrees |
| **antenna_elevation** | Integer | No | Angular degrees |

## Key Notes
- `image_path` specifies a local file path relative to the Terraform working directory
- RF model selection influences wireless network optimization calculations
- Floors must reference a parent Building via `parent_name`
- Applicable to both SDA fabric and non-fabric deployments
