<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/aaa/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE AAA Configuration Data Model

## Overview

AAA (Authentication, Authorization, and Accounting) is a comprehensive security framework that provides centralized access control for network devices and resources.

## Root Configuration Structure

### `configuration.aaa`

The top-level AAA container with the following properties:

| Attribute | Type | Required | Constraint | Default |
|-----------|------|----------|-----------|---------|
| `new_model` | Boolean | No | `true`, `false` | — |
| `session_id` | Choice | No | `common`, `unique` | — |
| `local_authentication_type` | Choice | No | `enable`, `local` | — |
| `local_authorization` | Boolean | No | `true`, `false` | — |
| `local_authentication_max_fail_attempts` | Integer | No | 1–65535 | — |
| `radius_dynamic_author` | Boolean | No | `true`, `false` | — |
| `radius_dynamic_author_clients` | List | No | `[radius_dynamic_author_clients]` | — |
| `radius_groups` | List | No | `[radius_groups]` | — |
| `tacacs_groups` | List | No | `[tacacs_groups]` | — |
| `accounting` | Class | No | `[accounting]` | — |
| `authentication` | Class | No | `[authentication]` | — |
| `authorization` | Class | No | `[authorization]` | — |
| `radius` | Class | No | `[radius]` | — |
| `tacacs` | Class | No | `[tacacs]` | — |
| `usernames` | List | No | `[usernames]` | — |

## Sub-Classes

### `radius_dynamic_author_clients`

Dynamic Authorization (CoA) RADIUS client configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `ip` | IP Address | **Yes** | — |
| `key_type` | Choice | No | `0`, `6`, `7` |
| `key` | String | No | — |

### `radius_groups`

Named RADIUS server group.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `name` | String | **Yes** | — |
| `deadtime` | Integer | No | 0–1440 minutes |
| `server_names` | List[String] | No | — |
| `source_interface_type` | Choice | No | `Loopback`, `Vlan`, `GigabitEthernet`, `TwoGigabitEthernet`, `FiveGigabitEthernet`, `TenGigabitEthernet`, `TwentyFiveGigabitEthernet`, `FortyGigabitEthernet`, `HundredGigabitEthernet` |
| `source_interface_id` | String or Integer | No | Integer: 0+ |

### `tacacs_groups`

Named TACACS+ server group.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `name` | String | **Yes** | — |
| `vrf` | String | No | — |
| `server_names` | List[String] | No | — |
| `source_interface_type` | Choice | No | Interface type choices (same as RADIUS) |
| `source_interface_id` | String or Integer | No | Integer: 0+ |

### `accounting`

Accounting policy configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `update_newinfo_periodic` | Integer | No | — |
| `system_guarantee_first` | Boolean | No | `true`, `false` |
| `identities` | List | No | `[identities]` |
| `identity_default_start_stop_groups` | List[String] | No | — |
| `commands` | List | No | `[commands]` |
| `connections` | List | No | `[connections]` |
| `execs` | List | No | `[execs]` |
| `networks` | List | No | `[networks]` |
| `dot1x` | List | No | `[dot1x]` |
| `dot1x_defaults` | List | No | Any[String] |
| `dot1x_default_start_stop_broadcast` | Boolean | No | `true`, `false` |
| `dot1x_default_start_stop_group_broadcast` | Boolean | No | `true`, `false` |
| `dot1x_default_start_stop_group_logger` | Boolean | No | `true`, `false` |

#### `identities` (accounting sub-element)

Identity-specific accounting rules.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `name` | String | **Yes** | — |
| `start_stop_broadcast` | Boolean | No | `true`, `false` |
| `start_stop_group_broadcast` | Boolean | No | `true`, `false` |
| `start_stop_group_logger` | Boolean | No | `true`, `false` |
| `start_stop_groups` | List[String] | No | — |
| `identity_default_start_stop_groups` | List[String] | No | — |

#### `commands` (accounting sub-element)

Command-level accounting by privilege level.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `level` | Integer | **Yes** | 0–15 |
| `list_name` | String | **Yes** | — |
| `action_type` | Choice | No | `start-stop`, `stop-only` |
| `broadcast` | Boolean | No | `true`, `false` |
| `group_broadcast` | Boolean | No | `true`, `false` |
| `group_logger` | Boolean | No | `true`, `false` |
| `groups` | List[String] | No | — |

### `authentication`

Authentication method configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `logins` | List | No | `[logins]` |
| `dot1xs` | List | No | `[dot1xs]` |
| `dot1x_defaults` | List | No | String or `local` |
| `enable_defaults_legacy` | String/Choice | No | `enable`, `line`, `none` or regex pattern |
| `enable_defaults` | List | No | `[enable_defaults]` |

#### `logins` (authentication sub-element)

Login authentication lists.

| Attribute | Type | Required |
|-----------|------|----------|
| `list_name` | String | **Yes** |
| `broadcast` | Boolean | No |
| `group_broadcast` | Boolean | No |
| `group_logger` | Boolean | No |
| `groups` | List[String] | No |

#### `enable_defaults` (authentication sub-element)

Enable mode default authentication methods.

| Attribute | Type | Required |
|-----------|------|----------|
| `broadcast` | Boolean | No |
| `group_broadcast` | Boolean | No |
| `group_logger` | Boolean | No |
| `groups` | List[String] | No |

### `authorization`

Authorization policy configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `commands` | List | No | `[commands]` |
| `config_commands` | Boolean | No | `true`, `false` |
| `config_lists` | List | No | `[config_lists]` |
| `execs` | List | No | `[execs]` |
| `networks` | List | No | `[networks]` |

#### `commands` (authorization sub-element)

Command authorization by privilege level.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `level` | Integer | **Yes** | 0–15 |
| `list_name` | String | **Yes** | — |
| `broadcast` | Boolean | No | `true`, `false` |
| `group_broadcast` | Boolean | No | `true`, `false` |
| `group_logger` | Boolean | No | `true`, `false` |
| `groups` | List[String] | No | — |

### `radius`

RADIUS protocol configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `attributes` | List | No | `[attributes]` |
| `dead_criteria_time` | Integer | No | 1–120 seconds |
| `dead_criteria_tries` | Integer | No | 1–100 retries |
| `deadtime` | Integer | No | 1–1440 minutes |
| `servers` | List | No | `[servers]` |

#### `servers` (radius sub-element)

Individual RADIUS server configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `hostname` | String | **Yes** | — |
| `auth_port` | Integer | No | — |
| `acct_port` | Integer | No | — |
| `key_type` | Choice | No | `0`, `6`, `7` |
| `key` | String | No | — |
| `timeout` | Integer | No | — |
| `retransmit` | Integer | No | — |

### `tacacs`

TACACS+ protocol configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `timeout` | Integer | No | 1–1000 seconds |
| `directed_request` | Boolean | No | `true`, `false` |
| `directed_request_restricted` | Boolean | No | `true`, `false` |
| `directed_request_no_truncate` | Boolean | No | `true`, `false` |
| `key` | String | No | — |
| `encryption` | Choice | No | `0`, `6`, `7` |
| `attribute_allow_unknown` | Boolean | No | `true`, `false` |
| `servers` | List | No | `[servers]` |

#### `servers` (tacacs sub-element)

Individual TACACS+ server configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `hostname` | String | **Yes** | — |
| `port` | Integer | No | — |
| `key_type` | Choice | No | `0`, `6`, `7` |
| `key` | String | No | — |
| `timeout` | Integer | No | — |

### `usernames`

Local user account configuration.

| Attribute | Type | Required | Constraint |
|-----------|------|----------|-----------|
| `name` | String | **Yes** | — |
| `privilege` | Integer | No | 0–15 |
| `description` | String | No | — |
| `password_encryption` | Choice | No | `0`, `6`, `7` |
| `password` | String | No | — |
| `secret_encryption` | Choice | No | `0`, `5`, `8`, `9` |
| `secret` | String | No | — |

## Guidelines and Limitations

- Enable `new_model` to activate command accounting based on privilege level and method lists
- RADIUS/TACACS group names must be referenced consistently throughout authentication/authorization/accounting policies
- Source interface must exist on the device before AAA group configuration
- Encryption types: `0` (plaintext), `5`/`6`/`7` (various hashing), `8`/`9` (proprietary algorithms)
- Deadtime values prevent temporary server unavailability from affecting all requests
- Local authentication serves as fallback when external servers are unreachable
