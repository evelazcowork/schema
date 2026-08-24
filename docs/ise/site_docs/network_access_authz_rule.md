# ISE Network Access Authorization Rule

_Source: https://netascode.cisco.com/docs/data_models/ise/network_access/network_access_authorization_rule/_
_Fetched: 2026-08-18_

## Overview

Location: **Work Centers → Network Access → Policy Sets → [Policy Set Name] → Authorization Policy**

## Data Model Structure

### authorization_rules (nested under policy_sets)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **name** | String | Regex: `^[\w\d\_\-\. \(\)]+$` | Yes | — |
| **state** | Choice | `enabled`, `disabled` | No | `enabled` |
| **condition** | Class | References condition object | No | — |
| **profiles** | List | String values | No | — |
| **security_group** | String | — | No | — |

### condition

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| **type** | Choice | `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock` | Yes | — |
| **is_negate** | Boolean | true/false | No | `false` |
| **dictionary_name** | String | — | No | — |
| **attribute_name** | String | — | No | — |
| **operator** | Choice | See full operator list in policy_set doc | No | — |
| **attribute_value** | String | — | No | — |
| **dictionary_value** | String | — | No | — |
| **name** | String | — | No | — |
| **children** | List | Nested condition objects (recursive) | No | — |

## Key Notes

- Conditions support nested hierarchical structures via recursive `children` elements
- The condition type determines how it evaluates (reference, attributes, logical AND, or logical OR)
- Rule names permit word characters, digits, underscores, hyphens, periods, spaces, and parentheses
- Profiles are applied when the authorization rule conditions match
- Security group assignment is optional
