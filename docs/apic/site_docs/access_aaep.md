# AAEP (Attachable Access Entity Profile)

_Source: https://netascode.cisco.com/docs/data_models/apic/access_policies/aaep/_
_Fetched: 2026-08-18_

## Overview

The AAEP enables association between access interfaces and external domains (physical, routed, or VMware VMM domains). Location: `Fabric` → `Access Policies` → `Policies` → `Global` → `Attachable Access Entity Profiles`

**Important**: When enabling `infra_vlan`, configure the infrastructure VLAN ID under `access_policies`.

## Configuration Structure

### Top-Level: access_policies

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| **aaeps** | List | No | Collection of AAEP definitions |
| **infra_vlan** | Integer | No | Infrastructure VLAN ID (must be set if any AAEP uses `infra_vlan: true`) |

### AAEP Definition: aaeps

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Alphanumeric, `_.:-`, max 64 chars | Yes | — |
| **description** | String | Alphanumeric + special chars, max 128 | No | — |
| **infra_vlan** | Boolean | `true` / `false` | No | `false` |
| **physical_domains** | List[String] | Domain names, max 64 chars each | No | — |
| **routed_domains** | List[String] | Domain names, max 64 chars each | No | — |
| **vmware_vmm_domains** | List[String] | Domain names, max 64 chars each | No | — |
| **nutanix_vmm_domains** | List[String] | Domain names, max 64 chars each | No | — |
| **endpoint_groups** | List | EPG associations | No | — |

### EPG Association: endpoint_groups

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **tenant** | String | Alphanumeric, `_.:-`, max 64 chars | Yes | — |
| **application_profile** | String | Alphanumeric, `_.:-`, max 64 chars | Yes | — |
| **endpoint_group** | String | Alphanumeric, `_.:-`, max 64 chars | Yes | — |
| **vlan** | Integer | Range: 1–4096 | No | — |
| **primary_vlan** | Integer | Range: 1–4096 | No | — |
| **secondary_vlan** | Integer | Range: 1–4096 | No | — |
| **mode** | Choice | `regular`, `native`, `untagged` | No | `regular` |
| **deployment_immediacy** | Choice | `immediate`, `lazy` | No | `lazy` |

## Usage Examples

**Basic AAEP with Physical Domain:**
```yaml
apic:
  access_policies:
    aaeps:
      - name: AAEP1
        physical_domains:
          - PHY1
```

**Multi-domain AAEP with Infrastructure VLAN:**
```yaml
apic:
  access_policies:
    infra_vlan: 10
    aaeps:
      - name: AAEP1
        infra_vlan: true
        physical_domains: [PHY1]
        routed_domains: [ROUTED1]
        vmware_vmm_domains: [VMM1]
```

**AAEP with EPG Association:**
```yaml
apic:
  access_policies:
    infra_vlan: 10
    aaeps:
      - name: AAEP1
        physical_domains: [PHY1]
        endpoint_groups:
          - tenant: ABC
            application_profile: AP1
            endpoint_group: EPG1
            vlan: 1234
            mode: untagged
            deployment_immediacy: immediate
```

## Key Notes

- The `infra_vlan` parameter enables infrastructure VLAN extension to non-ACI domains (useful for Microsoft SCVMM and OpFlex integrations)
- Multiple domain types can be associated to a single AAEP
- EPG associations bulk-configure interfaces with specified VLANs
- Name validation enforces strict alphanumeric + underscore, period, colon, hyphen constraints
