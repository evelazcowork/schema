# IOS-XR Router IS-IS Configuration

_Source: https://netascode.cisco.com/docs/data_models/iosxr/device/router_isis/_
_Fetched: 2026-08-18_

## Overview

IS-IS link-state IGP supporting multiple address families (IPv4, IPv6, multicast) with segment routing, flexible algorithms, and TI-LFA fast reroute.

## Core Structure

**Main Container:** `routing.isis_processes`

- **id** (String, mandatory): Process identifier
- Supports per-level configuration overrides

## Key Configuration Categories

### Process-Level Settings
- Routing: NSR/NSF, instance ID, protocol shutdown
- Timers: LSP refresh, generation intervals, check intervals
- Authentication: LSP passwords, keychain support
- Hierarchy: IS-type (level-1, level-1-2, level-2-only)

### Advanced Features
- **Segment Routing**: Global block (range 16000-1048575)
- **Overload Bit**: Startup conditions, external/interlevel advertisement
- **Distribute Link State**: Level selection, throttling, filtering
- **Max Metric**: Dynamic metric advertisement

### Interface Configuration
- ISIS Interface configuration
- ISIS Address Family settings
- ISIS Interface Address Family parameters

### Per-Level Overrides
- LSP refresh intervals
- Overload bit settings
- LSP MTU
- Timers and password policies

## Notable Constraints

| Parameter | Range |
|-----------|-------|
| LSP MTU | 128-8979 bytes |
| Refresh intervals | 1-65535 seconds |
| Lifetime values | 1-65535 seconds |
| Segment Routing global block | 16000-1048575 |

## Capabilities

- Carrier-grade redundancy
- Traffic engineering
- Multi-topology support
- Flexible algorithm for path computation
- TI-LFA fast reroute
