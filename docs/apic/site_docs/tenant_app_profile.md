# Application Profile

_Source: https://netascode.cisco.com/docs/data_models/apic/tenants/application_profile/_
_Fetched: 2026-08-18_

## Overview

The Application Profile is a container object within ACI tenants that organizes endpoint groups and other networking constructs.

**Location in GUI:** `Tenants` » `[Tenant Name]` » `Application Profiles`

## Data Model Structure

### application_profiles (apic.tenants)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **alias** | String | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$` | No | — |
| **description** | String | Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **managed** | Boolean | `true`, `false` | No | `true` |
| **ndo_managed** | Boolean | `true`, `false` | No | `false` |

## Usage Example

```yaml
apic:
  tenants:
    - name: ABC
      application_profiles:
        - name: AP1
          alias: AP1-ALIAS
          description: My AP Desc
```

## Notes

- The `managed` flag is relevant only for Terraform workflows
- When `managed: false`, Terraform assumes the profile already exists
- `ndo_managed` indicates Multi-Site Orchestrator governance
- Application profiles serve as containers for endpoint groups and related objects
