# IOSXE: arp

ARP (Object)

Elements:
- incomplete_entries
- proxy_disable
- entry_learn
- inspection_filters
- inspection_validate_src_mac
- inspection_validate_dst_mac
- inspection_validate_ip
- inspection_validate_allow_zeros
- inspection_log_buffer_entries
- inspection_log_buffer_logs_entries
- inspection_log_buffer_logs_interval
- inspection_vlan

## Attributes

- **incomplete_entries** (`object`) - Incomplete Entries (Integer, String)
- **proxy_disable** (`boolean`) - Proxy Disable (Boolean)
- **entry_learn** (`object`) - Entry Learn (Integer, String)
- **inspection_filters** (`array`) - Inspection Filters (List - Object)

Elements:
- name (required)
- vlans
  - **name** (`string`) **(required)** - Name (String)
  - **vlans** (`array`) - Vlans (List - Object)

Elements:
- ids
- ranges
- static
    - **ids** (`object`) - Ids (Array, String)
    - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`object`) **(required)** - From (Integer, String)
      - **to** (`object`) **(required)** - To (Integer, String)
    - **static** (`boolean`) - Static (Boolean)
- **inspection_validate_src_mac** (`boolean`) - Inspection Validate Src MAC (Boolean)
- **inspection_validate_dst_mac** (`boolean`) - Inspection Validate Dst MAC (Boolean)
- **inspection_validate_ip** (`boolean`) - Inspection Validate IP (Boolean)
- **inspection_validate_allow_zeros** (`boolean`) - Inspection Validate Allow Zeros (Boolean)
- **inspection_log_buffer_entries** (`object`) - Inspection Log Buffer Entries (Integer, String)
- **inspection_log_buffer_logs_entries** (`object`) - Inspection Log Buffer Logs Entries (Integer, String)
- **inspection_log_buffer_logs_interval** (`object`) - Inspection Log Buffer Logs Interval (Integer, String)
- **inspection_vlan** (`string`) - Inspection Vlan (String)