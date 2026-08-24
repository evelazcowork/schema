# VLAN Pool Configuration

_Source: https://netascode.cisco.com/docs/data_models/apic/access_policies/vlan_pool/_
_Fetched: 2026-08-18_

## Overview
VLAN pools are located in the ACI fabric under **Fabric > Access Policies > Pools > VLAN**. They define collections of VLAN ranges for allocation to physical domains and other fabric resources.

## Data Model Structure

### access_policies (apic)

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| **vlan_pools** | List | `[vlan_pools]` | No | — |

### vlan_pools (apic.access_policies)

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | **Yes** | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **allocation** | Choice | `static` \| `dynamic` | No | `static` |
| **ranges** | List | `[ranges]` | No | — |

### ranges (apic.access_policies.vlan_pools)

| Attribute | Type | Constraint | Mandatory | Default |
|-----------|------|-----------|-----------|---------|
| **from** | Integer | Min: 1, Max: 4096 | **Yes** | — |
| **to** | Integer | Min: 1, Max: 4096 | No | — |
| **allocation** | Choice | `inherit` \| `static` \| `dynamic` | No | `inherit` |
| **role** | Choice | `external` \| `internal` | No | `external` |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |

## Configuration Examples

### Static External VLAN Pool
```yaml
apic:
  access_policies:
    vlan_pools:
      - name: STATIC1
        description: "Static VLAN Pool"
        allocation: static
        ranges:
          - from: 4000
            to: 4002
            role: external
            description: "Range #1"
```

### Dynamic Internal VLAN Pool
```yaml
apic:
  access_policies:
    vlan_pools:
      - name: DYNAMIC_INTERNAL
        description: "Dynamic VLAN Pool for Internal Networks"
        allocation: dynamic
        ranges:
          - from: 100
            to: 150
            role: internal
            description: "General Internal VLANs"
          - from: 200
            to: 210
            role: internal
            description: "Project VLANs"
```

## Key Notes

- **Allocation modes**: Static pools reserve specific VLANs; dynamic pools allow flexible assignment
- **Role types**: External pools integrate with outside systems; internal pools serve fabric-internal purposes
- **Range inheritance**: Child ranges can inherit allocation strategy from parent pool via `inherit` setting
- **Name validation**: Pool names support alphanumerics, underscores, periods, hyphens, and colons (max 64 characters)
