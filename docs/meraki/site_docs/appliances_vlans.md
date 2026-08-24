# Meraki Appliance VLAN Configuration

_Source: https://netascode.cisco.com/docs/data_models/meraki/networks_appliance/vlans/_
_Fetched: 2026-08-18_

## Overview

VLAN configuration enables network segmentation, subnet management, and DHCP services on Meraki appliances.

### Known Limitation

"When IPv6 is enabled on a VLAN, one cannot configure DHCP on the same VLAN."

## Data Model Structure

### Root Level: `appliance`

Located at: `meraki.domains.organizations.networks`

| Attribute | Type | Required | Details |
|-----------|------|----------|---------|
| **vlans** | List | No | Collection of VLAN configurations |

## VLAN Configuration Class: `vlans`

Located at: `meraki.domains.organizations.networks.appliance`

### Core Network Settings

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | 1-127 characters | No | — |
| **vlan_id** | Integer or String | 1-4094 (integer) or range pattern | Yes | — |
| **subnet** | String | IPv4 CIDR regex pattern | No | — |
| **appliance_ip** | IP Address | Valid IPv4 | No | — |

### IPv6 Configuration

| Attribute | Type | Required | Details |
|-----------|------|----------|---------|
| **ipv6** | Class | No | Contains prefix assignments |

**IPv6 Sub-attributes:**
- `enabled` (Boolean): Enable/disable IPv6
- `prefix_assignments` (List): Multiple prefix configurations

### DHCP Settings

| Attribute | Type | Options | Required | Default |
|-----------|------|---------|----------|---------|
| **dhcp_handling** | Choice | "Do not respond", "Relay DHCP", "Run DHCP server" | No | "Run a DHCP server" |
| **dhcp_lease_time** | Choice | 30 min, 1 hour, 4 hours, 12 hours, 1 day, 1 week | No | — |
| **mandatory_dhcp** | Boolean | true/false | No | false |
| **dhcp_boot_options** | Boolean | true/false | No | — |

### DHCP Relay Configuration

| Attribute | Type | Required |
|-----------|------|----------|
| **dhcp_relay_server_ips** | List (IPs) | No |
| **dhcp_boot_next_server** | IP | No |
| **dhcp_boot_filename** | String (1-127 chars) | No |

### DNS Configuration

| Attribute | Type | Options | Default |
|-----------|------|---------|---------|
| **dns_nameservers** | String | upstream_dns, google_dns, opendns, custom | upstream_dns |

### Advanced Networking

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **vpn_nat_subnet** | String | IPv4 CIDR regex | No |
| **cidr** | String | Comma-separated CIDR entries | No |
| **mask** | Integer | 0-32 | No |
| **group_policy_name** | String | 1-127 characters | No |
| **template_vlan_type** | Choice | same, unique | No |

## DHCP Options: `dhcp_options`

List of custom DHCP options

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **code** | String | 2-254 range pattern | **Yes** |
| **type** | Choice | hex, integer, ip, text | **Yes** |
| **value** | String | 1-127 characters | **Yes** |

## IP Reservation: `fixed_ip_assignments`

Static IP assignments by MAC address

| Attribute | Type | Constraints | Required |
|-----------|------|-------------|----------|
| **name** | String | 1-127 characters | **Yes** |
| **mac** | MAC Address | Valid MAC format | **Yes** |
| **ip** | IP Address | Valid IPv4 | **Yes** |

## Reserved IP Ranges: `reserved_ip_ranges`

Exclude IP ranges from DHCP pool

| Attribute | Type | Required |
|-----------|------|----------|
| **start** | IP Address | **Yes** |
| **end** | IP Address | **Yes** |
| **comment** | String (1-127 chars) | **Yes** |

## IPv6 Prefix Assignments: `prefix_assignments`

Located at: `vlans.ipv6`

| Attribute | Type | Required | Details |
|-----------|------|----------|---------|
| **disabled** | Boolean | **Yes** | Enable/disable prefix |
| **autonomous** | Boolean | No | SLAAC mode when true |
| **static_prefix** | IP (CIDR) | No | Static IPv6 prefix |
| **static_appliance_ip6** | IP | No | Static appliance IPv6 |
| **origin** | Class | No | Prefix source configuration |

**Origin Sub-attributes:**
- `type` (Choice, **Required**): "independent" or "internet"
- `interfaces` (List): WAN interface names (1-10 chars each, optional)

## Configuration Example

Three example VLAN configurations:
- **VLAN 10**: Standard DHCP setup with PXE boot, Google DNS, printer reservations
- **VLAN 20**: Similar configuration with custom DNS servers
- **VLAN 30**: IPv6-enabled with dual-prefix assignments on separate WAN interfaces
