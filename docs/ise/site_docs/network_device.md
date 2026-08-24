# ISE Network Device Configuration

_Source: https://netascode.cisco.com/docs/data_models/ise/network_resources/network_device/_
_Fetched: 2026-08-18_

## Overview

Manages network devices in Cisco ISE.
Location: `Administration` → `Network Resources` → `Network Devices`

## Core Structure

### network_devices

| Attribute | Type | Required | Default | Notes |
|-----------|------|----------|---------|-------|
| `name` | String | Yes | — | Pattern: alphanumeric, underscore, hyphen, period |
| `description` | String | No | — | — |
| `ips` | List | No | — | Array of IP address entries |
| `profile_name` | String | No | `Cisco` | Device profile identifier |
| `model_name` | String | No | — | Hardware model designation |
| `software_version` | String | No | — | Firmware version |
| `network_device_groups` | List | No | — | Group memberships |
| `authentication_network_protocol` | Choice | No | — | `RADIUS`, `TACACS_PLUS` |

## IP Configuration

### ips

| Attribute | Type | Constraints | Default |
|-----------|------|-------------|---------|
| `ip` | String | Required | — |
| `ip_exclude` | String | Optional | — |
| `mask` | Integer | Range 0–128 | `32` |

## RADIUS Settings

| Attribute | Type | Default | Notes |
|-----------|------|---------|-------|
| `shared_secret` | String | — | Authentication key |
| `second_shared_secret` | String | — | Backup secret |
| `coa_port` | Integer (1–65535) | `1700` | Change of Authorization port |
| `dtls_required` | Boolean | `false` | DTLS enforcement |
| `dtls_dns_name` | String | — | DTLS hostname |
| `enable_key_wrap` | Boolean | `false` | Key wrapping toggle |
| `encryption_key` | String | — | Encryption credential |
| `encryption_key_format` | Choice | `ASCII` | `ASCII`, `HEXADECIMAL` |
| `message_authenticator_code_key` | String | — | MACK credential |

## TACACS+ Settings

| Attribute | Type | Options | Default |
|-----------|------|---------|---------|
| `connect_mode_options` | Choice | `OFF`, `ON_LEGACY`, `ON_DRAFT_COMPLIANT` | `OFF` |
| `shared_secret` | String | — | — |

## SNMP Settings

| Attribute | Type | Default | Notes |
|-----------|------|---------|-------|
| `version` | Choice | — | `ONE`, `TWO_C`, `THREE` |
| `ro_community` | String | — | Read-only community (v1/v2c) |
| `polling_interval` | Integer | `28800` | Range 600–86400 or 0 |
| `link_trap_query` | Boolean | `true` | Enable link traps |
| `mac_trap_query` | Boolean | `true` | Enable MAC traps |
| `originating_policy_services_node` | String | — | PSN hostname |

### SNMPv3-specific

| Attribute | Type | Options |
|-----------|------|---------|
| `username` | String | — |
| `security_level` | Choice | `NO_AUTH`, `AUTH`, `PRIV` |
| `auth_protocol` | Choice | `MD5`, `SHA`, `SHA2` |
| `auth_password` | String | — |
| `privacy_protocol` | Choice | `DES`, `AES128`, `AES192`, `AES256`, `3DES` |
| `privacy_password` | String | — |

## TrustSec Settings

| Attribute | Type | Default | Notes |
|-----------|------|---------|-------|
| `device_id` | String | — | Device identifier |
| `device_password` | String | — | Authentication credential |
| `rest_api_username` | String | — | REST API access |
| `rest_api_password` | String | — | REST API credential |
| `download_environment_data_every_x_seconds` | Integer | `86400` | Sync interval |
| `download_peer_authorization_policy_every_x_seconds` | Integer | `86400` | Policy refresh |
| `re_authentication_every_x_seconds` | Integer | `86400` | Re-auth timeout |
| `download_sgacl_lists_every_x_seconds` | Integer | `86400` | SGACL refresh |
| `other_sga_devices_to_trust_this_device` | Boolean | `true` | Peer trust |
| `send_configuration_to_device` | Boolean | `false` | Config push |
| `send_configuration_to_device_using` | Choice | `DISABLE_ALL` | `ENABLE_USING_COA`, `ENABLE_USING_CLI`, `DISABLE_ALL` |
| `include_when_deploying_sgt_updates` | Boolean | `false` | SGT deployment |

## Configuration Examples

### Minimal RADIUS

```yaml
ise:
  network_resources:
    network_devices:
      - name: Router1
        ips:
          - ip: 10.1.2.3
        radius:
          shared_secret: Cisco123
```

### SNMPv3

```yaml
ise:
  network_resources:
    network_devices:
      - name: Switch2
        ips:
          - ip: 10.1.2.5
        snmp:
          version: THREE
          username: snmpv3user
          security_level: PRIV
          auth_protocol: SHA2
          privacy_protocol: AES256
```
