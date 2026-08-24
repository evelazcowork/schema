# Catalyst Center: Wireless SSID
_Source: https://netascode.cisco.com/docs/data_models/catalyst_center/wireless/ssid/_
_Date: 2026-08-18_

## Overview
SSIDs represent wireless network identities deployed at the global level and attached to Wireless Network Profiles for site-level implementation. They support both SDA fabric and traditional/FlexConnect deployments.

## Class: `wireless.ssids`

### Required Attributes

| Attribute | Type | Allowed Values |
|-----------|------|----------------|
| **name** | String | User-defined identifier |
| **auth_type** | Choice | `WPA2_ENTERPRISE`, `WPA2_PERSONAL`, `OPEN`, `WPA3_ENTERPRISE`, `WPA3_PERSONAL`, `WPA2_WPA3_PERSONAL`, `WPA2_WPA3_ENTERPRISE`, `OPEN_SECURED` |
| **wlan_type** | Choice | `Enterprise`, `Guest` |

### Optional Security Attributes

| Attribute | Type | Details |
|-----------|------|---------|
| **passphrase** | String | Required for personal auth types |
| **auth_key_sae** | Boolean | SAE authentication support |
| **auth_key_psk** | Boolean | Pre-shared key authentication |
| **auth_key8021x** | Boolean | 802.1X authentication |
| **auth_servers** | List[IP] | RADIUS authentication server addresses |
| **acct_servers** | List[IP] | RADIUS accounting server addresses |

### Optional QoS & Traffic Attributes

| Attribute | Type | Options/Range |
|-----------|------|---------------|
| **egress_qos** | Choice | `PLATINUM`, `SILVER`, `GOLD`, `BRONZE` |
| **ingress_qos** | Choice | `PLATINUM-UP`, `SILVER-UP`, `GOLD-UP`, `BRONZE-UP` |
| **client_rate_limit** | Integer | 8000-100000000000 (or 0 disabled) |

### Optional Client Management Attributes

| Attribute | Type | Range |
|-----------|------|-------|
| **basic_service_set_client_idle_timeout** | Integer | 15-100000 seconds |
| **client_exclusion_timeout** | Integer | 0-2147483647 seconds |
| **session_timeout** | Integer | 1-86400 seconds (or 0 disabled) |
| **sleeping_client_timeout** | Integer | 10-43200 seconds |

### Optional Coverage & Performance Attributes

| Attribute | Type | Values |
|-----------|------|--------|
| **fast_transition** | Choice | `ADAPTIVE`, `DISABLE`, `ENABLE` |
| **ssid_radio_type** | Choice | `Triple Band`, `5GHz`, `2.4GHz`, `6GHz`, `2.4GHz and 5GHz`, etc. |
| **ghz24_policy** | Choice | `dot11-g-only`, `dot11-bg-only` |
| **broadcast_ssid** | Boolean | true/false |

### Optional Frame Protection & Encryption

| Attribute | Type | Options |
|-----------|------|---------|
| **protected_management_frame** | Choice | `REQUIRED`, `DISABLED`, `OPTIONAL` |
| **mft_client_protection** | Choice | `OPTIONAL`, `DISABLED`, `REQUIRED` |
| **rsn_cipher_suite_ccmp128** | Boolean | - |
| **rsn_cipher_suite_gcmp128** | Boolean | - |
| **rsn_cipher_suite_ccmp256** | Boolean | - |
| **rsn_cipher_suite_gcmp256** | Boolean | - |

### Nested: `multi_psk_settings`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **priority** | String | Yes | Prioritization identifier |
| **passphrase** | String | No | Pre-shared key |
| **passphrase_type** | Choice | No | `ASCII`, `HEX` |

## Key Notes
- SSIDs created globally attach to Wireless Network Profiles for deployment
- QoS classification applies per-SSID for traffic prioritization
- Protected management frames recommended for security-sensitive environments
