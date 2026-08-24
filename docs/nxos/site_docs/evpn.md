# NX-OS EVPN Configuration Data Model

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/evpn/
> Retrieved: 2026-08-18

## Overview

The EVPN module enables Layer 2 and Layer 3 connectivity across VXLAN overlay networks using BGP-based MAC and IP route advertisement. It manages per-VNI configuration including route distinguisher assignment, route target policies, and multisite border gateway settings.

## Core Configuration Structure

### Top-Level Element: `evpn`

Located under: `nxos.devices.configuration.evpn`

**Child Elements:**
- `multisite_border_gateway` (optional, class)
- `vnis` (optional, list)

---

## Multisite Border Gateway Configuration

### `multisite_border_gateway`

Configures border gateway settings for DCI (Data Center Interconnect) scenarios.

| Attribute | Type | Required | Constraints | Notes |
|-----------|------|----------|-------------|-------|
| `site_id` | Integer | **Yes** | Min: 1, Max: 281474976710655 | Unique identifier for the site in multisite deployment |
| `dci_advertise_pip` | Boolean | No | true/false | Controls PIP (Primary IP) advertisement over DCI |
| `delay_restore_time` | Integer | No | Min: 30, Max: 1000 (seconds) | Timer for restore delay operations |
| `df_election_time` | Number | No | Min: 1, Max: 1000 (seconds) | Designated Forwarder election timer |
| `fabric_advertise_pip` | Boolean | No | true/false | Enables PIP advertisement within fabric |
| `split_horizon_per_site` | Boolean | No | true/false | Enables per-site split-horizon filtering |

---

## VNI Configuration

### `vnis` (List)

Container for individual VNI definitions. Each entry configures a Virtual Network Identifier.

#### VNI Entry Parameters

| Attribute | Type | Required | Constraints | Notes |
|-----------|------|----------|-------------|-------|
| `vni` | Integer | **Yes** | Min: 1, Max: 16777215 | VXLAN VNI identifier (L2 or L3) |
| `rd` | String | No | Format: AS:value or IP:value | Route Distinguisher for the VNI |
| `route_target_both_auto` | Boolean | No | true/false | Auto-derives RT from VNI (when true, ignores explicit RT config) |
| `route_target_imports` | List (String) | No | Format: AS:value or IP:value | Explicit route targets for import filtering |
| `route_target_exports` | List (String) | No | Format: AS:value or IP:value | Explicit route targets for export filtering |
| `table_map` | String | No | Policy name | Route policy for table filtering |
| `table_map_filter` | Boolean | No | true/false | Enables filtering via table map policy |

---

## Usage Patterns & Examples

### Pattern 1: Auto Route Targets (L2 VNI Bridging)

```yaml
vni: 10101
rd: 10.1.100.3:10101
route_target_both_auto: true
```

The system auto-derives import/export RTs; explicit RT lists are ignored.

### Pattern 2: Explicit Route Targets (Multi-Tenant)

```yaml
vni: 10101
rd: 10.1.100.3:10101
route_target_imports:
  - "65000:10101"
route_target_exports:
  - "65000:10101"
```

Enables cross-tenant or shared L2 domain stretching via selective RT imports/exports.

### Pattern 3: Table Map Filtering

```yaml
vni: 10101
rd: 10.1.100.3:10101
route_target_both_auto: true
table_map: EVPN-TABLE-MAP
table_map_filter: true
```

Route policy applied for advanced filtering on EVPN routes.

### Pattern 4: Multisite DCI Configuration

```yaml
multisite_border_gateway:
  site_id: 1
  dci_advertise_pip: true
  delay_restore_time: 300
  df_election_time: 2.0
  fabric_advertise_pip: true
  split_horizon_per_site: true
```

Configures border gateway for inter-fabric connectivity with split-horizon isolation.

---

## Key Design Notes

- **Auto RT vs. Explicit RT:** Setting `route_target_both_auto: true` overrides any manually specified route target lists
- **L2 vs. L3 VNIs:** L2 VNIs (typically < 11000) handle bridged traffic; L3 VNIs (> 11000) route between VRFs
- **Split-Horizon:** Per-site split-horizon prevents duplicate MAC/IP advertisements across DCI links
- **DF Election:** Designates forwarders for redundancy; lower election times enable faster convergence
