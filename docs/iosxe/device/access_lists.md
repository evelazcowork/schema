# IOSXE: access_lists

Access Lists (Object)

Elements:
- standard
- extended
- role_based
- as_path

## Attributes

- **standard** (`array`) - Standard (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- remark
- action
- prefix
- prefix_mask
- any
- host
- log
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **remark** (`string`) - Remark (String)
    - **action** (`object`) - Action (String, String)
    - **prefix** (`object`) - Prefix (String, String)
    - **prefix_mask** (`object`) - Prefix Mask (String, String)
    - **any** (`boolean`) - Any (Boolean)
    - **host** (`object`) - Host (String, String)
    - **log** (`boolean`) - Log (Boolean)
- **extended** (`array`) - Extended (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- remark
- action
- protocol
- service_object_group
- source
- ...
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **remark** (`string`) - Remark (String)
    - **action** (`object`) - Action (String, String)
    - **protocol** (`object`) - Protocol (String, Integer, String)
    - **service_object_group** (`string`) - Service Object Group (String)
    - **source** (`object`) - Source (Object)

Elements:
- prefix
- prefix_mask
- any
- host
- object_group
- fqdn_group
- port_type
- port
- addition...
      - **prefix** (`object`) - Prefix (String, String)
      - **prefix_mask** (`object`) - Prefix Mask (String, String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`object`) - Host (String, String)
      - **object_group** (`string`) - Object Group (String)
      - **fqdn_group** (`string`) - FQDN Group (String)
      - **port_type** (`object`) - Port Type (String, String)
      - **port** (`object`) - Port (Integer, String, String)
      - **additional_equal_ports** (`object`) - Additional Equal Ports (Array, String)
      - **port_range_from** (`object`) - Port Range From (Integer, String)
      - **port_range_to** (`object`) - Port Range To (Integer, String)
    - **destination** (`object`) - Destination (Object)

Elements:
- prefix
- prefix_mask
- any
- host
- object_group
- fqdn_group
- port_type
- port
- add...
      - **prefix** (`object`) - Prefix (String, String)
      - **prefix_mask** (`object`) - Prefix Mask (String, String)
      - **any** (`boolean`) - Any (Boolean)
      - **host** (`object`) - Host (String, String)
      - **object_group** (`string`) - Object Group (String)
      - **fqdn_group** (`string`) - FQDN Group (String)
      - **port_type** (`object`) - Port Type (String, String)
      - **port** (`object`) - Port (Integer, String, String)
      - **additional_equal_ports** (`object`) - Additional Equal Ports (Array, String)
      - **port_range_from** (`object`) - Port Range From (Integer, String)
      - **port_range_to** (`object`) - Port Range To (Integer, String)
    - **tcp_flags** (`object`) - Tcp Flags (Array)
    - **established** (`boolean`) - Established (Boolean)
    - **fragments** (`boolean`) - Fragments (Boolean)
    - **dscp** (`object`) - DSCP (String, Integer, String)
    - **precedence** (`object`) - Precedence (String, Integer, String)
    - **tos** (`object`) - Tos (String, Integer, String)
    - **icmp_message_type** (`object`) - Icmp Message Type (String, Integer, String)
    - **icmp_message_code** (`object`) - Icmp Message Code (Integer, String)
    - **log** (`boolean`) - Log (Boolean)
    - **log_input** (`boolean`) - Log Input (Boolean)
- **role_based** (`array`) - Role Based (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- remark
- action
- protocol
- tcp_flags
- established
- fragme...
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **remark** (`string`) - Remark (String)
    - **action** (`object`) - Action (String, String)
    - **protocol** (`object`) - Protocol (String, Integer, String)
    - **tcp_flags** (`object`) - Tcp Flags (Array)
    - **established** (`boolean`) - Established (Boolean)
    - **fragments** (`boolean`) - Fragments (Boolean)
    - **dscp** (`object`) - DSCP (String, Integer, String)
    - **precedence** (`object`) - Precedence (String, Integer, String)
    - **tos** (`object`) - Tos (String, Integer, String)
    - **option** (`object`) - Option (String, Integer, String)
    - **time_range** (`object`) - Time Range (String, String)
    - **log** (`boolean`) - Log (Boolean)
    - **log_input** (`boolean`) - Log Input (Boolean)
    - **match_all** (`array`) - Match All (List - String)
    - **match_any** (`array`) - Match Any (List - String)
- **as_path** (`array`) - AS Path (List - Object)

Elements:
- number (required)
- entries
  - **number** (`object`) **(required)** - Number (Integer, String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- action (required)
- regex (required)
    - **action** (`object`) **(required)** - Action (String, String)
    - **regex** (`string`) **(required)** - Regex (String)