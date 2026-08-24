# Meraki Wireless SSID Base Configuration

_Source: https://netascode.cisco.com/docs/data_models/meraki/networks_wireless/ssid_settings/ssid_base/_
_Fetched: 2026-08-18_

## Overview

SSID Base Configuration enables comprehensive wireless network service management. Located at **Wireless > Configure > SSIDs**.

## Root Class: `wireless`

**Path:** `meraki.domains.organizations.networks`

| Attribute | Type | Mandatory | Notes |
|-----------|------|-----------|-------|
| **ssids** | List | No | Container for SSID configurations |

## Class: `ssids`

**Path:** `meraki.domains.organizations.networks.wireless`

### Network Identity & Visibility

| Attribute | Type | Mandatory | Default | Constraints |
|-----------|------|-----------|---------|-------------|
| **name** | String | No | — | 1-127 characters |
| **enabled** | Boolean | No | `false` | true/false |
| **visible** | Boolean | No | `true` | true/false |
| **available_on_all_aps** | Boolean | No | `true` | true/false |
| **availability_tags** | List[String] | No | — | Each: 1-255 characters |
| **ssid_number** | Choice | No | — | 0-14 |

### Authentication & Security

| Attribute | Type | Mandatory | Default | Constraints |
|-----------|------|-----------|---------|-------------|
| **auth_mode** | Choice | No | — | `open`, `psk`, `8021x-radius`, `8021x-meraki`, `8021x-localradius`, `8021x-nac`, `8021x-entra`, `8021x-google`, `ipsk-without-radius`, `ipsk-with-radius`, `ipsk-with-radius-easy-psk`, `ipsk-with-nac`, `open-enhanced`, `open-with-radius`, `open-with-nac` |
| **encryption_mode** | Choice | No | — | `open`, `wep`, `wpa`, `wpa-eap` |
| **psk** | String | No | — | 1-64 characters |
| **wpa_encryption_mode** | Choice | No | — | `WPA1 only`, `WPA2 only`, `WPA1 and WPA2`, `WPA3 Transition Mode`, `WPA3 only`, `WPA3 192-bit Security` |
| **enterprise_admin_access** | Choice | No | — | `access enabled`, `access disabled` |

### 802.11w (Protected Management Frames)

| Attribute | Type | Mandatory |
|-----------|------|-----------|
| **enabled** | Boolean | No |
| **required** | Boolean | No |

### 802.11r (Fast Roaming)

| Attribute | Type | Mandatory |
|-----------|------|-----------|
| **enabled** | Boolean | No |
| **adaptive** | Boolean | No |

### Splash Page & Guest Access

| Attribute | Type | Mandatory | Default | Constraints |
|-----------|------|-----------|---------|-------------|
| **splash_page** | Choice | No | `None` | `None`, `Click-through splash page`, `Password-protected with LDAP`, `Password-protected with Meraki RADIUS`, `Password-protected with custom RADIUS`, `Password-protected with Active Directory`, `SMS authentication`, `Sponsored guest`, `Google OAuth`, `Microsoft Entra ID`, `Facebook Wi-Fi`, `Google Apps domain`, `Billing`, `Cisco ISE`, `Systems Manager Sentry` |
| **splash_guest_sponsor_domains** | List[String] | No | — | Each: 1-127 characters |
| **oauth_allowed_domains** | List[String] | No | — | Each: 1-127 characters |

### Network Assignment & Routing

| Attribute | Type | Mandatory | Default | Constraints |
|-----------|------|-----------|---------|-------------|
| **ip_assignment_mode** | Choice | No | `NAT mode` | `NAT mode`, `Bridge mode`, `Layer 3 roaming`, `Ethernet over GRE`, `Layer 3 roaming with a concentrator`, `VPN` |
| **use_vlan_tagging** | Boolean | No | — | true/false |
| **vlan_id** | Integer or String | No | — | 1-4094 or VLAN range pattern |
| **default_vlan_id** | Integer or String | No | — | 1-4094 or VLAN range pattern |
| **concentrator_network_name** | String | No | — | 1-127 characters |
| **secondary_concentrator_network_name** | String | No | — | 1-127 characters |
| **disassociate_clients_on_vpn_failover** | Boolean | No | — | true/false |

### Network Segmentation & Access Control

| Attribute | Type | Mandatory | Constraints |
|-----------|------|-----------|-------------|
| **walled_garden** | Boolean | No | true/false |
| **walled_garden_ranges** | List | No | IPv4, CIDR, or FQDN; each 1-255 chars |
| **lan_isolation** | Boolean | No | true/false |
| **mandatory_dhcp** | Boolean | No | true/false |

### Performance & Bandwidth

| Attribute | Type | Mandatory | Default | Constraints |
|-----------|------|-----------|---------|-------------|
| **min_bitrate** | Choice | No | `11` | `1`, `2`, `5.5`, `6`, `9`, `11`, `12`, `18`, `24`, `36`, `48`, `54` |
| **band_selection** | Choice | No | `Dual band operation` | `Dual band operation`, `5 GHz band only`, `Dual band operation with Band Steering` |
| **per_client_bandwidth_limit_up** | Integer | No | 0 | 0-1,000,000 kbps |
| **per_client_bandwidth_limit_down** | Integer | No | 0 | 0-1,000,000 kbps |
| **per_ssid_bandwidth_limit_up** | Integer | No | 0 | 0-1,000,000 kbps |
| **per_ssid_bandwidth_limit_down** | Integer | No | 0 | 0-1,000,000 kbps |
| **speed_burst** | Boolean | No | `false` | true/false |

### Content & Security Filtering

| Attribute | Type | Mandatory |
|-----------|------|-----------|
| **adult_content_filtering** | Boolean | No |
| **firewall_l3_firewall_rules** | Class | No |
| **firewall_l7_firewall_rules** | List[Class] | No |

## Key Implementation Notes

1. **Authentication Methods:** `auth_mode` determines authentication pathway
2. **VLAN Management:** Use `vlan_id` for standard or `ap_tags_and_vlan_ids` for location-specific
3. **Bandwidth Limiting:** Per-client limits apply individually; per-SSID limits apply network-wide
4. **Encryption:** WPA3 options require compatible clients; Transition Mode supports both WPA2/WPA3
5. **Roaming:** `dot11r` fast roaming requires supported hardware
