<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/dhcp/ -->
<!-- Fetched: 2026-08-18 -->

# DHCP Configuration for IOS-XE Devices

## Overview

DHCP (Dynamic Host Configuration Protocol) manages automated IP address allocation and network configuration. Features include relay functionality for cross-segment request forwarding, snooping for transaction monitoring and validation, and Option 82 support for enhanced visibility and control.

## Data Model Structure

### Root Configuration

**Path:** `iosxe.devices.configuration.dhcp`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `compatibility_suboption_link_selection` | Choice | `cisco`, `standard` | No | — |
| `compatibility_suboption_server_override` | Choice | `cisco`, `standard` | No | — |
| `relay_information_trust_all` | Boolean | `true`, `false` | No | — |
| `relay_information_option_default` | Boolean | `true`, `false` | No | — |
| `relay_information_option_vpn` | Boolean | `true`, `false` | No | — |
| `snooping` | Boolean | `true`, `false` | No | — |
| `snooping_information_option` | Boolean | `true`, `false` | No | — |
| `snooping_information_option_allow_untrusted` | Boolean | `true`, `false` | No | — |
| `snooping_information_option_format_remote_id_hostname` | Boolean | `true`, `false` | No | — |
| `snooping_information_option_format_remote_id_string` | String | — | No | — |
| `snooping_vlans` | Class | `[snooping_vlans]` | No | — |

### Snooping VLANs Configuration

**Path:** `iosxe.devices.configuration.dhcp.snooping_vlans`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `ids` | List | Integer [1–4094] | No | — |
| `ranges` | List | `[ranges]` | No | — |

### VLAN Range Definition

**Path:** `iosxe.devices.configuration.dhcp.snooping_vlans.ranges`

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| `from` | Integer | [1–4094] | **Yes** | — |
| `to` | Integer | [1–4094] | **Yes** | — |

## Configuration Example

```yaml
iosxe:
  devices:
    - name: Device1
      configuration:
        dhcp:
          compatibility_suboption_link_selection: cisco
          compatibility_suboption_server_override: standard
          relay_information_trust_all: true
          relay_information_option_default: true
          relay_information_option_vpn: true
          snooping: true
          snooping_information_option: true
          snooping_information_option_allow_untrusted: true
          snooping_information_option_format_remote_id_hostname: true
          snooping_information_option_format_remote_id_string: "custom-remote-id"
          snooping_vlans:
            ids: [10, 20, 100]
            ranges:
              - from: 200
                to: 210
```

## Key Features

- **Relay Options:** Configure DHCP relay behavior including trust settings and VPN support
- **Snooping:** Enable DHCP snooping with optional Option 82 for security and monitoring
- **VLAN Control:** Define specific VLANs or ranges where snooping applies
- **Remote ID Formatting:** Support hostname-based or custom string remote identification
