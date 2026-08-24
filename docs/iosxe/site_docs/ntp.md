<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/ntp/ -->
<!-- Fetched: 2026-08-18 -->

# NTP Configuration for IOS-XE Devices

## Overview

NTP (Network Time Protocol) is a hierarchical time synchronization protocol that maintains accurate time across network devices by synchronizing with authoritative sources and distributing precise timing information throughout infrastructure.

## Data Model Structure

### Primary Configuration Class

**`ntp`** (under `iosxe.devices.configuration`)

Parent relationship: `configuration` → `ntp`

## Complete Attribute Reference

### Global NTP Settings

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `authenticate` | Boolean | true/false | No | — |
| `logging` | Boolean | true/false | No | — |
| `master` | Boolean | true/false | No | — |
| `master_stratum` | Integer | 1-15 | No | — |
| `passive` | Boolean | true/false | No | — |
| `update_calendar` | Boolean | true/false | No | — |
| `clock_period` | Integer | 0–4,294,967,295 | No | — |
| `delete_mode` | Choice | `all` or `attributes` | No | — |

### Access Control

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `access_group_peer_acl` | String | — | No | — |
| `access_group_query_only_acl` | String | — | No | — |
| `access_group_serve_acl` | String | — | No | — |
| `access_group_serve_only_acl` | String | — | No | — |

### Source Interface Configuration

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel, PortChannelSubinterface | No | — |
| `source_interface_id` | String or Integer | Integer: 0+ | No | — |

### Authentication Keys (List)

**`authentication_keys`** array containing objects with:

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `number` | Integer | 1–4,294,967,295 | **Yes** | — |
| `mode` | Choice | md5, cmac_aes_128, hmac_sha1, hmac_sha2_256, sha1, sha2 | No | — |
| `key` | String | — | No | — |
| `encryption_type` | Integer | 0–4,294,967,295 | No | — |
| `trusted` | Boolean | true/false | No | — |

### NTP Servers (List)

**`servers`** array containing objects with:

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `ip` | IP Address | Valid IPv4/IPv6 | **Yes** | — |
| `vrf` | String | — | No | — |
| `source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel, PortChannelSubinterface | No | — |
| `source_interface_id` | String or Integer | Integer: 0+ | No | — |
| `key` | Integer | 1–4,294,967,295 | No | — |
| `prefer` | Boolean | true/false | No | — |
| `version` | Integer | 1–4 | No | — |
| `burst` | Boolean | true/false | No | — |
| `iburst` | Boolean | true/false | No | — |
| `periodic` | Boolean | true/false | No | — |

### NTP Peers (List)

**`peers`** array containing objects with:

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `ip` | IP Address | Valid IPv4/IPv6 | **Yes** | — |
| `vrf` | String | — | No | — |
| `source_interface_type` | Choice | Loopback, Vlan, GigabitEthernet, FiveGigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel | No | — |
| `source_interface_id` | String or Integer | Integer: 0+ | No | — |
| `key` | Integer | 1–4,294,967,295 | No | — |
| `prefer` | Boolean | true/false | No | — |
| `version` | Integer | 1–4 | No | — |

## Key Functional Areas

**Authentication:** Configure cryptographic authentication using multiple key modes (MD5, SHA variants, AES-CMAC) with trust relationships.

**Time Source Configuration:** Establish server and peer relationships with VRF support, interface binding, and version negotiation.

**Access Control:** Implement granular ACL-based restrictions for peer access, query-only operations, and service availability.

**Device Role:** Configure as NTP master or passive participant with configurable stratum levels.
