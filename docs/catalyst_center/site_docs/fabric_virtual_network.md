# Catalyst Center: Layer 3 Virtual Network
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/fabric/layer_3_virtual_network/_
_Date: 2026-08-18_

## Overview
Layer 3 Virtual Networks provide isolated routing domains within the SD-Access fabric for network segmentation.

## Class: `fabric.l3_virtual_networks`

| Name | Type | Required | Description |
|------|------|----------|-------------|
| **name** | String | Yes | The L3 Virtual Network identifier |
| **anchor_site** | String | No | Designates a fabric site as the routing anchor for this VN |

## Usage Pattern
1. **Global Definition**: Create L3 VNs at the fabric level with descriptive names
2. **Site Assignment**: Assign created VNs to specific fabric sites via `fabric_sites` configuration
3. **Selective Deployment**: Different sites can have different combinations of VNs

## Integration Points
- Assigned to **Fabric Sites** via the `l3_virtual_networks` property
- Host **Anycast Gateways** for endpoint connectivity
- Connect to external networks through **Layer 3 Handoffs** on **Border Devices**

## Naming Examples
- Department: FINANCE_VN, HR_VN, ENGINEERING_VN
- Service type: WEB_SERVICES_VN, DATABASE_SERVICES_VN
- Security zone: SECURE_ZONE_VN, DMZ_ZONE_VN
- Environment: PRODUCTION_VN, DEVELOPMENT_VN
- Multi-tenant: TENANT_A_PROD_VN
