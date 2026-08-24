# NDO Schema Bridge Domain

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/bridge_domain/
> Fetched: 2026-08-18

## Overview

The Bridge Domain data model for NDO enables configuration of Layer 2 and Layer 3 bridge domains within multi-site ACI schemas.

## Core Properties

| Attribute | Type | Constraint | Required | Default |
|-----------|------|-----------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **unicast_routing** | Boolean | — | No | `true` |
| **l2_stretch** | Boolean | — | No | `true` |
| **arp_flooding** | Boolean | — | No | `false` |
| **l3_multicast** | Boolean | — | No | `false` |

## Traffic Handling

| Attribute | Type | Options | Default |
|-----------|------|---------|---------|
| **l2_unknown_unicast** | Choice | `proxy`, `flood` | `proxy` |
| **multi_destination_flooding** | Choice | `bd-flood`, `encap-flood`, `drop` | `bd-flood` |
| **unknown_ipv4_multicast** | Choice | `flood`, `opt-flood` | `flood` |
| **unknown_ipv6_multicast** | Choice | `flood`, `opt-flood` | `flood` |

## Advanced Options

| Attribute | Type | Constraint | Default |
|-----------|------|-----------|---------|
| **intersite_bum_traffic** | Boolean | — | `false` |
| **optimize_wan_bandwidth** | Boolean | — | `false` |
| **ep_move_detection_mode** | Choice | `garp`, `none` | `none` |
| **virtual_mac** | MAC Address | — | — |

## Relationships

- **VRF**: Required reference to a Virtual Routing and Forwarding context
- **Subnets**: Optional list of IP subnets with scope (`private`/`public`), shared status, and gateway settings
- **Sites**: Optional multi-site configuration with per-site subnets and L3Out attachments
- **DHCP Policies**: Optional DHCP relay and option policy associations

## Notes

Supports both Layer 2 (`unicast_routing: false`) and Layer 3 (`unicast_routing: true`) deployment models across single and multi-site fabric deployments.
