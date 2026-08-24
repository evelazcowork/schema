# SD-WAN: Edge Device Template
_Source: https://netascode.cisco.com/docs/data_models/sdwan/edge_device_templates/device_template/_
_Date: 2026-08-18_

## Overview
Device templates define a device's complete operational configuration by combining multiple feature templates. Specific to Catalyst SD-WAN edge devices.

## Supported Device Models
**Catalyst:** C1101, C1109, C1111, C1112, C1113, C1116, C1117, C1118, C1121, C1126, C1127, C1128, C1131, C1161, C8000V, C8200, C8300, C8500
**ISR:** ISR-4221, ISR-4321, ISR-4331, ISR-4351, ISR-4431, ISR-4451-X, ISR-4461, ISR1100
**ASR:** ASR-1001, ASR-1002, ASR-1006
**IR:** IR-1101, IR-1821, IR-1831, IR-1833, IR-1835, IR-8140H, IR-8340

## Primary Attributes

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | Pattern: `^[^<>!&" ]{1,128}$` |
| **description** | String | Yes | Free-text |
| **device_model** | Choice | Yes | Must match supported model list |

## Essential Templates

### System & Management (Required)
| Template | Required | Purpose |
|----------|----------|---------|
| **system_template** | Yes | Core system configuration |
| **logging_template** | Yes | Logging settings |
| **bfd_template** | Yes | Bidirectional Forwarding Detection |
| **omp_template** | Yes | Overlay Management Protocol |
| **global_settings_template** | Yes | Global device settings |
| **security_template** | Yes | Security policies |

### System & Management (Optional)
| Template | Purpose |
|----------|---------|
| **ntp_template** | Network Time Protocol |
| **aaa_template** | Authentication/Authorization/Accounting |
| **banner_template** | Login banners |
| **snmp_template** | SNMP monitoring |
| **cli_template** | CLI customizations |

## VPN Configuration

### vpn_0_template (Transport VPN - Required)
Contains: BGP, Ethernet interfaces, IPsec interfaces, SVI interfaces, GRE interfaces, cellular interfaces, OSPF, Secure Internet Gateway

### vpn_512_template (Management VPN - Required)
Contains: Ethernet interfaces, SVI interfaces

### vpn_service_templates (Service VPNs - Optional, List)
Each contains: BGP, Ethernet interfaces, IGMP, IPsec interfaces, Multicast, OSPF, PIM, SVI interfaces

## Advanced Features (Optional)
| Component | Type | Notes |
|-----------|------|-------|
| **cellular_controller_templates** | List | Cellular support |
| **switchport_templates** | List | Switch port config |
| **localized_policy** | String | Device-specific policies |
| **security_policy** | Class | Advanced security |
| **thousandeyes_template** | String | Third-party monitoring |

## Naming Conventions
- Pattern: `^[^<>!&" ]{1,128}$`
- Maximum length: 128 characters
- Prohibited characters: `<`, `>`, `!`, `&`, `"`, spaces at boundaries

## Key Notes
- Templates are composable - references to feature templates by name establish dependencies
- Device model selection determines available interface types and features
- VPN 0 and 512 are mandatory; service VPNs are optional
- All mandatory templates must have corresponding feature templates defined elsewhere
