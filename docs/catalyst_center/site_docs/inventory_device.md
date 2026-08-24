# Catalyst Center Device Data Model
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/inventory/device/_
_Date: 2026-08-18_

## Overview
The Device data model manages network equipment within Catalyst Center's inventory system. Devices must progress through discovery, site assignment, and provisioning states before operational use.

## Root Level: `inventory`

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `devices` | List | No | Collection of managed devices |

## Device Object: `devices`

### Basic Identity
| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `name` | String | **Yes** | Device identifier |
| `fqdn_name` | String | No | Fully qualified domain name |

### Device Classification
| Attribute | Type | Required | Options |
|-----------|------|----------|---------|
| `type` | Choice | No | `AccessPoint` |
| `device_role` | Choice | **Yes** | `ACCESS`, `CORE`, `DISTRIBUTION`, `BORDER ROUTER` |
| `state` | Choice | **Yes** | `INIT`, `PNP`, `PROVISION`, `REPROVISION`, `ASSIGN`, `MARK_FOR_REPLACEMENT` |

### Network Parameters
| Attribute | Type | Required | Format |
|-----------|------|----------|--------|
| `device_ip` | IP Address | No | Valid IP format |
| `pid` | String/Null | No | Product identifier |
| `serial_number` | String/Null | No | Hardware serial |

### Site & Fabric Assignment
| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `site` | String | **Yes** | Site name reference |
| `fabric_site` | String | No | Fabric-specific site |
| `fabric_zone` | String | No | Zone within fabric |
| `fabric_roles` | List[Choice] | No | `BORDER_NODE`, `CONTROL_PLANE_NODE`, `EDGE_NODE`, `WIRELESS_CONTROLLER_NODE`, `EMBEDDED_WIRELESS_CONTROLLER_NODE` |

### Wireless Configuration
| Attribute | Type | Required | Options |
|-----------|------|----------|---------|
| `enable_wireless` | Boolean | No | true/false |
| `rf_profile` | String | No | Radio frequency profile reference |
| `enable_rolling_ap_upgrade` | Boolean | No | true/false |
| `ap_reboot_percentage` | Choice | No | `5`, `15`, `25` |
| `primary_managed_ap_locations` | List[String] | No | Primary AP management sites |
| `secondary_managed_ap_locations` | List[String] | No | Secondary AP management sites |

### Image Management
| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `image_name` | String | No | OS image identifier |
| `image_id` | String | No | Unique image reference |
| `image_skip` | Boolean | No | Skip image upgrade if true |

### Configuration Management
| Attribute | Type | Required | Options |
|-----------|------|----------|---------|
| `clean_up_config` | Boolean | No | true/false |

### Templates & Assignments
| Attribute | Type | Required | Format |
|-----------|------|----------|--------|
| `onboarding_template` | Object | No | See template structure below |
| `dayn_templates` | Object | No | Day-N templates (regular/composite) |
| `tags` | List[String] | No | Arbitrary tag assignments |

### Hardware Stack Configuration
| Attribute | Type | Required | Format |
|-----------|------|----------|--------|
| `stack` | Object | No | Stack configuration |

### Interface Management
| Attribute | Type | Required | Format |
|-----------|------|----------|--------|
| `port_assignments` | List[Object] | No | Individual port configs |
| `port_channels` | List[Object] | No | Port channel aggregations |

## Nested Objects

### `stack`
| Attribute | Type | Required | Options |
|-----------|------|----------|---------|
| `top_of_stack_serial_number` | String | **Yes** | Stack leader identifier |
| `cabling_scheme` | Choice | **Yes** | `1A`, `1B` |

### `onboarding_template`
| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `name` | String | **Yes** | Template reference |
| `variables` | List[Object] | No | Template variables (name/value pairs) |

### `dayn_templates`
| Attribute | Type | Required | Options |
|-----------|------|----------|---------|
| `regular` | List[Object] | No | Standard templates |
| `composite` | List[Object] | No | Composite templates |
| `redeploy_template` | Choice | No | `ALWAYS`, `NEVER`, `ON_CHANGE` |

### `port_assignments`
| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `interface_name` | String | No | Physical interface identifier |
| `interfaces_range` | String | No | Regex: `^[A-Za-z]+\d+(/\d+)+-\d+(/\d+)+$` |
| `interface_description` | String | No | User-friendly label |
| `connected_device_type` | Choice | **Yes** | `USER_DEVICE`, `ACCESS_POINT`, `TRUNKING_DEVICE`, `AUTHENTICATOR_SWITCH`, `SUPPLICANT_BASED_EXTENDED_NODE` |
| `data_vlan_name` | String | No | VLAN for data traffic |
| `voice_vlan_name` | String | No | VLAN for voice traffic |
| `security_group_name` | String | No | TrustSec group assignment |
| `authenticate_template_name` | Choice | No | `No Authentication`, `Open Authentication`, `Closed Authentication`, `Low Impact` |

### `port_channels`
| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `id` | Integer | **Yes** | Channel number identifier |
| `connected_device_type` | Choice | **Yes** | `TRUNK`, `EXTENDED_NODE` |
| `protocol` | Choice | No | `ON`, `LACP`, `PAGP` |
| `description` | String | No | Channel description |
| `interface_names` | List[String] | **Yes** | Member interface list |
| `native_vlan_id` | Integer | No | Range: 1-4094 |
| `allowed_vlan_ranges` | String | No | VLAN range specification |

## Key Provisioning States

**Lifecycle**: `INIT` → `PNP` → `PROVISION` → `REPROVISION` → `ASSIGN` → Operational

## Important Notes

1. **Site Assignment**: Every device requires a valid `site` reference
2. **Device Role**: Mandatory classification drives supported fabric functions
3. **Port Configuration**: Range syntax uses hyphen notation (e.g., `Eth1/1-5/1`)
4. **VLAN Constraints**: Native VLAN and allowed ranges apply only to trunk ports
5. **Template Redeployment**: `ON_CHANGE` redeploy only triggers on variable modification
