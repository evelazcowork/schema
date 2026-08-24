<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/snmp_server/ -->
<!-- Fetched: 2026-08-18 -->

# SNMP Server Configuration Reference

## Overview

SNMP Server enables network monitoring and management through standardized access to device operational data, configuration parameters, and event notifications. It supports SNMPv1, SNMPv2c, and SNMPv3 with security features including authentication, encryption, and access control.

## Core Parameters

### Basic Configuration

| Parameter | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `chassis_id` | String | — | No | Device identifier |
| `contact` | String | — | No | Administrative contact |
| `location` | String | — | No | Device location |
| `packet_size` | Integer | 484–17,892 bytes | No | Maximum SNMP packet size |
| `queue_length` | Integer | 1–5,000 | No | Message queue capacity |
| `ifindex_persist` | Boolean | true/false | No | Persist interface indices |
| `system_shutdown` | Boolean | true/false | No | Enable system shutdown via SNMP |

### Logging & Operations

| Parameter | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `enable_logging_getop` | Boolean | true/false | No | Log GET operations |
| `enable_logging_setop` | Boolean | true/false | No | Log SET operations |
| `enable_informs` | Boolean | true/false | No | Enable SNMP informs |
| `enable_traps` | Boolean | true/false | No | Enable SNMP traps |

### Source Interfaces

| Parameter | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `source_interface_informs_type` | Choice | Loopback, Vlan, GigabitEthernet, TenGigabitEthernet, FortyGigabitEthernet, HundredGigabitEthernet, PortChannel, PortChannelSubinterface | No | Source for informs |
| `source_interface_informs_id` | String | — | No | Interface identifier |
| `source_interface_traps_type` | Choice | (same as informs_type) | No | Source for traps |
| `source_interface_traps_id` | String | — | No | Interface identifier |

## Collections

### Groups
Contains SNMPv3 group definitions with security level mappings (noauth, auth, priv).

**Structure:**
- `name` (String, required)
- `v3_security_levels` (List)

### Users
SNMPv3 user credentials and authentication settings.

**Structure:**
- `name` (String, required)
- `group` (String, required)
- `v3_authentication` (Class, required)

### SNMP Communities
Legacy SNMPv1/v2c community strings for access control.

**Structure:**
- List of community definitions

### Views
MIB view definitions restricting object access.

**Structure:**
- List of view definitions

### Contexts
SNMP context names.

**Structure:**
- List of context strings

## Trap Configuration

The `traps` section enables/disables specific trap types via boolean flags:

**Authentication & System:** snmp_authentication, snmp_coldstart, snmp_warmstart
**Link Events:** snmp_linkdown, snmp_linkup
**Routing Protocols:** ospf_*, eigrp, bgp, isis
**Security:** auth_framework_sec_violation, port_security
**Hardware:** entity, fru_ctrl, flash_*, power_ethernet_*
**Miscellaneous:** config, dhcp, hsrp, ip_multicast, tty, ipsla

## Management Hosts

| Parameter | Type | Constraints | Required | Notes |
|-----------|------|-------------|----------|-------|
| `ip` | IP | — | Yes | SNMP manager address |
| `vrf` | String | — | No | Virtual Routing & Forwarding |
| `community` | String | — | No | SNMPv1/v2c community string |
| `user` | String | — | No | SNMPv3 username |
| `version` | Choice | 1, 2c, 3 | No | SNMP protocol version |
| `encryption` | Choice | 0 (none), 6 (encrypted), 7 (proprietary) | No | Password encryption type |
| `security_level` | Choice | noauth, auth, priv | No | SNMPv3 security |

## Usage Notes

- At least one management host requires SNMPv3 authentication or community credentials
- Source interfaces must exist on the device
- Trap selection depends on enabled features/protocols
- SNMPv3 provides superior security compared to community-based versions
