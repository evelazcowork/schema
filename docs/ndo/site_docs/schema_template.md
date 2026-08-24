# NDO Schema Template

> Source: https://netascode.cisco.com/docs/data_models/ndo/schema/template/
> Fetched: 2026-08-18

## Overview

Templates in NDO schemas enable configuration definition and deployment across ACI fabrics. Two template types exist: `multi_site` for inter-site deployments and `autonomous` for independently operated fabric provisioning.

### GUI Location
- **Manage Path**: `Manage` > `Tenant Templates[Application]` > `Schema`
- **Application Path**: `Application Management` > `Schemas`

## Core Properties

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | — | Yes | — |
| **description** | String | Regex: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$` | No | — |
| **type** | Choice | `multi_site`, `autonomous` | No | `multi_site` |
| **tenant** | String | Regex: `^[a-zA-Z0-9_.:-]{1,64}$` | Yes | — |
| **sites** | List (String) | — | No | — |
| **deploy_order** | Integer | Range: 1-3 | No | — |

## Key Behaviors

- **deploy_order**: Controls deployment sequence; lower numbers deploy first
- **Type Impact**: 
  - `multi_site` supports inter-site configurations
  - `autonomous` provisions to independent ACI fabrics without intersite infrastructure

## Configuration Examples

### Single Site Multi-Site Template
```yaml
ndo:
  schemas:
    - name: example_schema
      templates:
        - name: site1_app_template
          type: multi_site
          tenant: tnt
          deploy_order: 1
          sites:
            - fabric_site1
```

### Multi-Site Stretched Template
```yaml
ndo:
  schemas:
    - name: example_schema
      templates:
        - name: stretched_app_template
          type: multi_site
          tenant: tnt
          deploy_order: 2
          sites:
            - fabric_site1
            - fabric_site2
```

### Autonomous Site Template
```yaml
ndo:
  schemas:
    - name: example_schema
      templates:
        - name: site3_app_template
          type: autonomous
          tenant: tnt
          sites:
            - fabric_site3
```
