# SD-WAN: System Feature Profile
_Source: https://netascode.cisco.com/docs/data_models/sdwan/feature_profiles/system/_
_Date: 2026-08-18_

## Overview
The system feature profile enables configuration of system-wide settings for SD-WAN edge routers.

## Class: `sdwan.feature_profiles.system_profiles`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| **name** | String | Yes | Pattern: `^[^&<>! "]{1,128}$` |
| **description** | String | No | Free-text |

## Example
```yaml
sdwan:
  feature_profiles:
    system_profiles:
      - name: system
        description: basic system profile
```
