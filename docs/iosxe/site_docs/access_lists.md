<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/access_list/ -->
<!-- Fetched: 2026-08-18 -->

# Access List Configuration - IOS-XE Data Model

## Overview

Access lists filter network traffic based on criteria like source/destination IP addresses, ports, and protocols. They enforce security policies, QoS, and network access control across interfaces and routing protocols.

## Access List Types

### 1. Standard Access Lists

- **Purpose**: Filter by source IP address only
- **Parameters**:
  - `name` (String, required): ACL identifier
  - `entries` (List): Contains sequence-based rules

**Entry Attributes**:

| Attribute | Type | Options | Required |
|-----------|------|---------|----------|
| sequence | Integer | — | Yes |
| remark | String | — | No |
| action | Choice | `deny`, `permit` | No |
| prefix | IP | — | No |
| prefix_mask | IP | — | No |
| any | Boolean | — | No |
| host | IP | — | No |
| log | Boolean | — | No |

### 2. Extended Access Lists

- **Purpose**: Filter by protocol, source, destination, port, and flags
- **Parameters**: Same structure as standard, plus enhanced matching

**Entry Attributes**:

| Attribute | Type | Options | Required |
|-----------|------|---------|----------|
| protocol | Mixed | `tcp`, `udp`, `icmp`, `ip`, `eigrp`, `ospf`, `gre`, `esp`, `ahp`, `igmp`, `ipinip`, `nos`, `pcp`, `pim`, or 0-255 | No |
| source | Class | Object containing prefix/host/any/object_group | No |
| destination | Class | Similar to source | No |
| tcp_flags | List | `ack`, `fin`, `psh`, `rst`, `syn`, `urg` | No |
| established | Boolean | — | No |
| fragments | Boolean | — | No |
| dscp | Mixed | Named values or 0-63 | No |
| precedence | Mixed | Named or 0-7 | No |
| tos | Mixed | Named values or 0-15 | No |
| icmp_message_type | Mixed | String or 0-255 | No |
| log_input | Boolean | — | No |

### 3. Role-Based Access Lists

- **Extended functionality** with time ranges and complex matching
- Sequence range: 1-2,147,483,647
- Supports `match_all` and `match_any` for TCP flags
- Includes `time_range` and `option` parameters

### 4. AS-Path Access Lists

- **Purpose**: BGP route filtering by AS path
- **Parameters**:
  - `number` (Integer): 1-500, required
  - `entries`: Action (permit/deny) + regex pattern

## Key Constraints

- Standard ACLs use simple IP matching; extended ACLs support granular protocol/port filtering
- Sequence numbers enforce evaluation order
- Role-based ACLs support time-range conditions and complex TCP flag matching
- AS-path entries require explicit regex patterns for route filtering
