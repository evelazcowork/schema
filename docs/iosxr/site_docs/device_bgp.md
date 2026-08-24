# IOS-XR Router BGP Configuration

_Source: https://netascode.cisco.com/docs/data_models/iosxr/device/router_bgp/_
_Fetched: 2026-08-18_

## Overview

Configures BGP on IOS-XR devices for routing information exchange between autonomous systems.

**Location:** `iosxr.devices.configuration.routing`

## Core Configuration

**Required:**
- `as_number`: Autonomous System number (1-4294967295 or string variable)

## Global BGP Settings

| Setting | Type | Range/Options |
|---------|------|---------------|
| `bgp_router_id` | String | IP address format |
| `bgp_default_local_preference` | Integer | 0-4294967295 |
| `bgp_cluster_id` | Integer/String | 1-4294967295 |

## Timers

| Timer | Type | Range |
|-------|------|-------|
| `timers_bgp_keepalive_interval` | Integer | 0-65535 |
| `timers_bgp_holdtime` | Integer | 3-65535 |
| `timers_bgp_holddown_zero` | Boolean | true/false |

## Bestpath Manipulation

- Cost community handling
- Route ID comparison
- AIGP metric processing
- IGP metric preferences
- MED comparison options
- AS-path processing
- Origin validation

## Advanced Features

- **Graceful Restart:** Controlled BGP restarts with stalepath handling
- **Confederation:** Support for confederated AS structures
- **MVPN:** Multicast VPN capability toggle
- **Segment Routing SRv6:** Integration with SR-IPv6 forwarding
- **NSR:** Non-stop routing options

## Neighbor Configuration

Supports:
- Individual neighbor definitions
- Neighbor groups
- Session groups
- Address family groups (AF groups)

## Address Families

- VRF-specific configurations
- Neighbor address family settings
- Redistribution policies

## Socket Buffer Tuning

- Receive buffer: 512-131072 bytes
- Send buffer: 4096-131072 bytes

## Notable Constraints

- Holdtime minimum: 3 seconds
- BGP scan interval: 5-3600 seconds
- Maximum neighbors: 1-15000
- Update message limit: 16-2048

## Data Normalization

Accepts both literal values and string variables using pattern syntax (`${variable}`).
