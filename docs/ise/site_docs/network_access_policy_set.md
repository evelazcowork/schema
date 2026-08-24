# ISE Network Access Policy Set

_Source: https://netascode.cisco.com/docs/data_models/ise/network_access/network_access_policy_set/_
_Fetched: 2026-08-18_

## Overview

Location: `Work Centers` → `Network Access` → `Policy Sets`

Defines conditional logic for network access authentication and authorization.

## Data Model Structure

### Class: `policy_sets`

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `name` | String | Regex: `^[\w\d\_\-\. ]+$` | Yes | — |
| `description` | String | — | No | — |
| `state` | Choice | `enabled`, `disabled`, `monitor` | No | `enabled` |
| `condition` | Class | Reference to condition object | No | — |
| `is_proxy` | Boolean | true/false | No | `false` |
| `service_name` | String | — | Yes | — |

## Condition Hierarchy

Supports nested conditional logic up to 6 levels deep.

### condition

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| `type` | Choice | `ConditionReference`, `ConditionAttributes`, `ConditionAndBlock`, `ConditionOrBlock` | Yes | — |
| `is_negate` | Boolean | true/false | No | `false` |
| `dictionary_name` | String | — | No | — |
| `attribute_name` | String | — | No | — |
| `operator` | Choice | See operators below | No | — |
| `attribute_value` | String | — | No | — |
| `dictionary_value` | String | — | No | — |
| `name` | String | — | No | — |
| `children` | List | Nested conditions (recursive) | No | — |

### Supported Operators

**String:** `contains`, `endsWith`, `equals`, `startsWith`, `notContains`, `notEndsWith`, `notEquals`, `notStartsWith`, `matches`, `in`, `notIn`

**Numeric:** `greaterOrEquals`, `greaterThan`, `lessOrEquals`, `lessThan`

**IP:** `ipEquals`, `ipGreaterThan`, `ipLessThan`, `ipNotEquals`

**MAC:** `macContains`, `macEndsWith`, `macEquals`, `macIn`, `macNotContains`, `macNotEndsWith`, `macNotEquals`, `macNotIn`, `macNotStartsWith`, `macStartsWith`

## Key Design Patterns

- **Condition Types:** Reference named conditions, define inline attributes, or create AND/OR logic blocks
- **Negation:** Apply logical NOT with `is_negate: true`
- **Proxy Support:** Enable with `is_proxy: true`
- **State Management:** Control policy activation via `state`
- **Nesting:** Levels 2-5 support full operators; Level 6 limited to `ConditionReference` and `ConditionAttributes`
