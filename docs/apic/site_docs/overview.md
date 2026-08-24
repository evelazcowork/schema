# APIC Data Model Overview

_Source: https://netascode.cisco.com/docs/data_models/apic/overview/_
_Fetched: 2026-08-18_

## Primary Sections

The APIC configuration is organized into six hierarchical levels:

| Section | Purpose | Examples |
|---------|---------|----------|
| `fabric_policies` | Fabric-level configurations | BGP route reflectors |
| `access_policies` | External/downlink interface configs | VLAN pools |
| `pod_policies` | Pod-level configurations | TEP pool addresses |
| `node_policies` | Node-level configurations | OOB management addresses |
| `interface_policies` | Interface-level configurations | Policy group assignments |
| `tenants` | Tenant-level configurations | VRFs, Bridge Domains |

## IPv6 Address Normalization

IPv6 addresses must conform to **RFC 5952 normalization standards** to prevent configuration drift when comparing YAML definitions with APIC state.

## Auto-Generation Feature

Master Setting:
```yaml
apic:
  auto_generate_switch_pod_profiles: true
```

### Naming Convention Placeholders

| Placeholder | Replacement |
|------------|-------------|
| `\g<id>` | Leaf node ID |
| `\g<name>` | Leaf hostname |
| `\g<fex>` | FEX ID |
| `\g<mod>` | Module number |
| `\g<port>` | Port number |
| `\g<sport>` | Sub-port number |
| `\g<switch1_id>` | First leaf node ID (vPC) |
| `\g<switch2_id>` | Second leaf node ID (vPC) |

### Configurable Naming Conventions

**Access Policies:**
- leaf_switch_profile_name
- leaf_interface_profile_name
- leaf_switch_selector_name
- leaf_interface_selector_name
- leaf_interface_selector_sub_port_name
- fex_profile_name
- fex_interface_selector_name
- spine_switch_profile_name
- spine_interface_profile_name
- spine_switch_selector_name
- spine_interface_selector_name
- vpc_group_name

**Fabric Policies:**
- leaf_switch_profile_name
- leaf_interface_profile_name
- leaf_switch_selector_name
- leaf_interface_selector_name
- spine_switch_profile_name
- spine_interface_profile_name
- spine_switch_selector_name
- spine_interface_selector_name
- pod_profile_name
- pod_profile_pod_selector_name

## Key Features

- Automatic profile generation when nodes are added to node_policies
- Automatic selector generation when interfaces are added to interface_policies
- Manual override capability for custom profile/selector definitions
- Configurations grouped by application point rather than object hierarchy
