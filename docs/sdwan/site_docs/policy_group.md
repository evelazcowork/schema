# SD-WAN: Policy Group
_Source: https://netascode.cisco.com/docs/data_models/sdwan/policy_groups/policy_group/_
_Date: 2026-08-18_

## Overview
Policy groups simplify the experience of configuring and deploying various policies on Cisco Catalyst SD-WAN devices. Available since v1.3.0.

## Class: `sdwan.policy_groups`

| Attribute | Type | Required | Constraints |
|-----------|------|----------|-------------|
| `name` | String | **Yes** | Pattern: `^[^&<>! "]{1,128}$` |
| `description` | String | No | Free-text |
| `application_priority` | String | No | Pattern: `^[^&<>! "]{1,128}$` |
| `ngfw_security` | String | No | Pattern: `^[^&<>! "]{1,128}$` |

## Examples

**Application Priority:**
```yaml
sdwan:
  policy_groups:
    - name: emea_policy
      description: policy group for branches in EMEA
      application_priority: emea_app_priority
```

**NGFW Security:**
```yaml
sdwan:
  policy_groups:
    - name: branch_security_policy
      description: policy group with NGFW security for branch sites
      ngfw_security: ngfw_profile
```

## Key Notes
- Policy groups serve as containers for assigning multiple policy profiles to SD-WAN devices
- Names must reference existing feature profile definitions
- A policy group can reference either application priority, NGFW security, or both
