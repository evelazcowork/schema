# ISE Device Administration Policy Set

_Source: https://netascode.cisco.com/docs/data_models/ise/device_admin/device_admin_policy_set/_
_Fetched: 2026-08-18_

## Overview

Location: **Work Centers → Device Administration → Device Admin Policy Sets**

## Class: `policy_sets`

**Namespace:** `ise.device_administration`

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `name` | String | Regex: `^[\w\d_\-\. ]+$` | No | — |
| `description` | String | — | No | — |
| `state` | Choice | `enabled`, `disabled`, `monitor` | No | `enabled` |
| `condition` | Class | Reference to condition | No | — |
| `is_proxy` | Boolean | true/false | No | `false` |
| `service_name` | String | — | **Yes** | — |

## Nested Class: `condition`

Supports nested AND/OR blocks, recursive up to 6 levels.

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `type` | Choice | `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock` | **Yes** | — |
| `is_negate` | Boolean | true/false | No | `false` |
| `dictionary_name` | String | — | No | — |
| `attribute_name` | String | — | No | — |
| `operator` | Choice | `contains`, `endsWith`, `equals`, `greaterOrEquals`, `greaterThan`, `in`, `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`, `lessOrEquals`, `lessThan`, `matches`, `notContains`, `notEndsWith`, `notEquals`, `notIn`, `notStartsWith`, `startsWith`, `macContains`, `macEndsWith`, `macEquals`, `macIn`, `macNotContains`, `macNotEndsWith`, `macNotEquals`, `macNotIn`, `macNotStartsWith`, `macStartsWith` | No | — |
| `attribute_value` | String | — | No | — |
| `dictionary_value` | String | — | No | — |
| `name` | String | — | No | — |
| `children` | List | Recursive nested conditions | No | — |

## Key Notes

- **service_name** is mandatory
- Condition types: Reference named conditions, define inline attributes, or create AND/OR blocks
- Recursive `children` supports unlimited nesting for complex boolean logic
- Same operator set as network access policy sets (string, numeric, IP, MAC operators)
