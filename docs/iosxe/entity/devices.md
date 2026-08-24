# IOSXE: devices

Devices (List - Object)

Elements:
- name (required)
- url
- host
- managed
- protocol
- version
- device_groups
- variables
- configuration
- templates
- cli_templates
- interface_group_policy

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **url** (`string`) - Url (String)
- **host** (`string`) - Host (String)
- **managed** (`boolean`) - Managed (Boolean)
- Default value: true
  - Default: `true`
- **protocol** (`string`) - Protocol (String)
- Allowed values: restconf, netconf
  - Allowed: `restconf`, `netconf`
- **version** (`string`) - Version (String)
- **device_groups** (`array`) - Device Groups (List - String)
- **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
- **configuration** (`object`) - Configuration (Object)

Elements:
- aaa
- access_lists
- arp
- banner
- bfd
- cdp
- clock
- community_lists
- crypto
- c...
  - **aaa** (`object`) - AAA (Object)

Elements:
- new_model
- session_id
- local_authentication_type
- local_authorization
- local_authenticatio...
    - **new_model** (`boolean`) - New Model (Boolean)
    - **session_id** (`object`) - Session ID (String, String)
    - **local_authentication_type** (`object`) - Local Authentication Type (String, String)
    - **local_authorization** (`object`) - Local Authorization (String, String)
    - **local_authentication_max_fail_attempts** (`object`) - Local Authentication Max Fail Attempts (Integer, String)
    - **radius_dynamic_author** (`boolean`) - Radius Dynamic Author (Boolean)
    - **radius_dynamic_author_clients** (`array`) - Radius Dynamic Author Clients (List - Object)

Elements:
- ip (required)
- key_type
- key
      - **ip** (`object`) **(required)** - IP (String, String)
      - **key_type** (`object`) - Key Type (String, String)
      - **key** (`string`) - Key (String)
    - **radius_groups** (`array`) - Radius Groups (List - Object)

Elements:
- name (required)
- deadtime
- server_names
- source_interface_type
- source_in...
      - **name** (`string`) **(required)** - Name (String)
      - **deadtime** (`object`) - Deadtime (Integer, String)
      - **server_names** (`object`) - Server Names (Array, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **tacacs_groups** (`array`) - Tacacs Groups (List - Object)

Elements:
- name (required)
- vrf
- server_names
- source_interface_type
- source_interfa...
      - **name** (`string`) **(required)** - Name (String)
      - **vrf** (`object`) - VRF (String, String)
      - **server_names** (`object`) - Server Names (Array, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **accounting** (`object`) - Accounting (Object)

Elements:
- update_newinfo_periodic
- system_guarantee_first
- identities
- identity_default_start_...
      - **update_newinfo_periodic** (`object`) - Update Newinfo Periodic (Integer, String)
      - **system_guarantee_first** (`boolean`) - System Guarantee First (Boolean)
      - **identities** (`array`) - Identities (List - Object)

Elements:
- name (required)
- start_stop_broadcast
- start_stop_group_broadcast
- start_stop...
        - **name** (`string`) **(required)** - Name (String)
        - **start_stop_broadcast** (`boolean`) - Start Stop Broadcast (Boolean)
        - **start_stop_group_broadcast** (`boolean`) - Start Stop Group Broadcast (Boolean)
        - **start_stop_group_logger** (`boolean`) - Start Stop Group Logger (Boolean)
        - **start_stop_groups** (`object`) - Start Stop Groups (Array, String)
        - **identity_default_start_stop_groups** (`object`) - Identity Default Start Stop Groups (Array, String)
      - **identity_default_start_stop_groups** (`object`) - Identity Default Start Stop Groups (Array, String)
      - **commands** (`array`) - Commands (List - Object)

Elements:
- level (required)
- list_name (required)
- action_type
- group_broadcast
- group_lo...
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **list_name** (`string`) **(required)** - List Name (String)
        - **action_type** (`object`) - Action Type (String, String)
        - **group_broadcast** (`boolean`) - Group Broadcast (Boolean)
        - **group_logger** (`boolean`) - Group Logger (Boolean)
        - **groups** (`object`) - Groups (Array, String)
      - **connections** (`array`) - Connections (List - Object)

Elements:
- name (required)
- none
- start_stop_broadcast
- start_stop_group_logger
- start...
        - **name** (`string`) **(required)** - Name (String)
        - **none** (`boolean`) - None (Boolean)
        - **start_stop_broadcast** (`boolean`) - Start Stop Broadcast (Boolean)
        - **start_stop_group_logger** (`boolean`) - Start Stop Group Logger (Boolean)
        - **start_stop_groups** (`object`) - Start Stop Groups (Array, String)
        - **stop_only_broadcast** (`boolean`) - Stop Only Broadcast (Boolean)
        - **stop_only_group_logger** (`boolean`) - Stop Only Group Logger (Boolean)
        - **stop_only_groups** (`object`) - Stop Only Groups (Array, String)
      - **execs** (`array`) - Execs (List - Object)

Elements:
- name (required)
- none
- start_stop_broadcast
- start_stop_group_logger
- start_stop_...
        - **name** (`string`) **(required)** - Name (String)
        - **none** (`boolean`) - None (Boolean)
        - **start_stop_broadcast** (`boolean`) - Start Stop Broadcast (Boolean)
        - **start_stop_group_logger** (`boolean`) - Start Stop Group Logger (Boolean)
        - **start_stop_groups** (`object`) - Start Stop Groups (Array, String)
        - **stop_only_broadcast** (`boolean`) - Stop Only Broadcast (Boolean)
        - **stop_only_group_logger** (`boolean`) - Stop Only Group Logger (Boolean)
        - **stop_only_groups** (`object`) - Stop Only Groups (Array, String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- name (required)
- start_stop_groups
        - **name** (`string`) **(required)** - Name (String)
        - **start_stop_groups** (`object`) - Start Stop Groups (Array, String)
      - **dot1x** (`array`) - Dot1X (List - Object)

Elements:
- name (required)
- start_stop_groups
- start_stop_broadcast
- start_stop_group_broadca...
        - **name** (`string`) **(required)** - Name (String)
        - **start_stop_groups** (`object`) - Start Stop Groups (Array, String)
        - **start_stop_broadcast** (`boolean`) - Start Stop Broadcast (Boolean)
        - **start_stop_group_broadcast** (`boolean`) - Start Stop Group Broadcast (Boolean)
        - **start_stop_group_logger** (`boolean`) - Start Stop Group Logger (Boolean)
      - **dot1x_defaults** (`array`) - Dot1X Defaults (List - String)
      - **dot1x_default_start_stop_broadcast** (`boolean`) - Dot1X Default Start Stop Broadcast (Boolean)
      - **dot1x_default_start_stop_group_broadcast** (`boolean`) - Dot1X Default Start Stop Group Broadcast (Boolean)
      - **dot1x_default_start_stop_group_logger** (`boolean`) - Dot1X Default Start Stop Group Logger (Boolean)
    - **authentication** (`object`) - Authentication (Object)

Elements:
- logins
- dot1xs
- dot1x_defaults
- enable_defaults_legacy
- enable_defaults
      - **logins** (`array`) - Logins (List - Object)

Elements:
- name (required)
- methods
        - **name** (`string`) **(required)** - Name (String)
        - **methods** (`array`) - Methods (List - String)
      - **dot1xs** (`array`) - Dot1Xs (List - Object)

Elements:
- name (required)
- methods
        - **name** (`string`) **(required)** - Name (String)
        - **methods** (`array`) - Methods (List - String)
      - **dot1x_defaults** (`array`) - Dot1X Defaults (List - String)
      - **enable_defaults_legacy** (`object`) - Enable Defaults Legacy (String, String, String)
      - **enable_defaults** (`array`) - Enable Defaults (List - Object)

Elements:
- method
- cache
        - **method** (`object`) - Method (String, String, String)
        - **cache** (`boolean`) - Cache (Boolean)
    - **authorization** (`object`) - Authorization (Object)

Elements:
- commands
- config_commands
- config_lists
- console
- execs
- networks
      - **commands** (`array`) - Commands (List - Object)

Elements:
- level (required)
- list_name (required)
- methods
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **list_name** (`string`) **(required)** - List Name (String)
        - **methods** (`array`) - Methods (List - String)
      - **config_commands** (`boolean`) - Config Commands (Boolean)
      - **config_lists** (`array`) - Config Lists (List - Object)

Elements:
- name (required)
- groups
        - **name** (`string`) **(required)** - Name (String)
        - **groups** (`array`) - Groups (List - Object)

Elements:
- cache
- method
          - **cache** (`boolean`) - Cache (Boolean)
          - **method** (`object`) - Method (String, String, String)
      - **console** (`boolean`) - Console (Boolean)
      - **execs** (`array`) - Execs (List - Object)

Elements:
- name (required)
- methods
        - **name** (`string`) **(required)** - Name (String)
        - **methods** (`array`) - Methods (List - String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- name (required)
- methods
        - **name** (`string`) **(required)** - Name (String)
        - **methods** (`array`) - Methods (List - String)
    - **radius** (`object`) - Radius (Object)

Elements:
- attributes
- dead_criteria_time
- dead_criteria_tries
- deadtime
- servers
      - **attributes** (`array`) - Attributes (List - Object)

Elements:
- number (required)
- attribute_31_parameters
- send_attributes
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **attribute_31_parameters** (`array`) - Attribute 31 Parameters (List - Object)

Elements:
- calling_station_id
- id_mac_format
- id_mac_lu_case
- id_send_nas_p...
          - **calling_station_id** (`object`) - Calling Station ID (String, String)
          - **id_mac_format** (`object`) - ID MAC Format (String, String)
          - **id_mac_lu_case** (`object`) - ID MAC Lu Case (String, String)
          - **id_send_nas_port_detail** (`boolean`) - ID Send Nas Port Detail (Boolean)
          - **id_send_mac_only** (`boolean`) - ID Send MAC Only (Boolean)
        - **send_attributes** (`array`) - Send Attributes (List - String)
      - **dead_criteria_time** (`object`) - Dead Criteria Time (Integer, String)
      - **dead_criteria_tries** (`object`) - Dead Criteria Tries (Integer, String)
      - **deadtime** (`object`) - Deadtime (Integer, String)
      - **servers** (`array`) - Servers (List - Object)

Elements:
- name (required)
- ip (required)
- authentication_port
- accounting_port
- timeout
-...
        - **name** (`string`) **(required)** - Name (String)
        - **ip** (`object`) **(required)** - IP (String, String)
        - **authentication_port** (`object`) - Authentication Port (Integer, String)
        - **accounting_port** (`object`) - Accounting Port (Integer, String)
        - **timeout** (`object`) - Timeout (Integer, String)
        - **retransmit** (`object`) - Retransmit (Integer, String)
        - **key** (`string`) - Key (String)
        - **encryption** (`object`) - Encryption (Integer)
        - **automate_tester_username** (`string`) - Automate Tester Username (String)
        - **automate_tester_ignore_acct_port** (`boolean`) - Automate Tester Ignore Acct Port (Boolean)
        - **automate_tester_probe_on_config** (`boolean`) - Automate Tester Probe On Config (Boolean)
        - **automate_tester_ignore_auth_port** (`boolean`) - Automate Tester Ignore Auth Port (Boolean)
        - **automate_tester_idle_time** (`object`) - Automate Tester Idle Time (Integer, String)
        - **pac_key** (`string`) - PAC Key (String)
        - **pac_key_encryption** (`object`) - PAC Key Encryption (Integer)
    - **tacacs** (`object`) - Tacacs (Object)

Elements:
- timeout
- directed_request
- directed_request_restricted
- directed_request_no_truncate
- k...
      - **timeout** (`object`) - Timeout (Integer, String)
      - **directed_request** (`boolean`) - Directed Request (Boolean)
      - **directed_request_restricted** (`boolean`) - Directed Request Restricted (Boolean)
      - **directed_request_no_truncate** (`boolean`) - Directed Request No Truncate (Boolean)
      - **key** (`string`) - Key (String)
      - **encryption** (`object`) - Encryption (Integer)
      - **attribute_allow_unknown** (`boolean`) - Attribute Allow Unknown (Boolean)
      - **servers** (`array`) - Servers (List - Object)

Elements:
- name (required)
- ip (required)
- timeout
- port
- key
- encryption
        - **name** (`string`) **(required)** - Name (String)
        - **ip** (`object`) **(required)** - IP (String, String)
        - **timeout** (`object`) - Timeout (Integer, String)
        - **port** (`object`) - Port (Integer, String)
        - **key** (`string`) - Key (String)
        - **encryption** (`object`) - Encryption (Integer)
    - **usernames** (`array`) - Usernames (List - Object)

Elements:
- name (required)
- privilege
- description
- password_encryption
- password
- secr...
      - **name** (`string`) **(required)** - Name (String)
      - **privilege** (`object`) - Privilege (Integer, String)
      - **description** (`string`) - Description (String)
      - **password_encryption** (`object`) - Password Encryption (String, String)
      - **password** (`string`) - Password (String)
      - **secret_encryption** (`object`) - Secret Encryption (String, String)
      - **secret** (`string`) - Secret (String)
  - **access_lists** (`object`) - Access Lists (Object)

Elements:
- standard
- extended
- role_based
- as_path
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
  - **arp** (`object`) - ARP (Object)

Elements:
- incomplete_entries
- proxy_disable
- entry_learn
- inspection_filters
- inspection_validate_sr...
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
  - **banner** (`object`) - Banner (Object)

Elements:
- exec
- login
- prompt_timeout
- motd
    - **exec** (`string`) - Exec (String)
    - **login** (`string`) - Login (String)
    - **prompt_timeout** (`string`) - Prompt Timeout (String)
    - **motd** (`string`) - Motd (String)
  - **bfd** (`object`) - BFD (Object)

Elements:
- multi_hop_templates
- single_hop_templates
- ipv4_maps
- ipv6_maps
- slow_timers
    - **multi_hop_templates** (`array`) - Multi Hop Templates (List - Object)

Elements:
- name (required)
- echo
- interval_milliseconds_both
- interval_millisec...
      - **name** (`string`) **(required)** - Name (String)
      - **echo** (`boolean`) - Echo (Boolean)
      - **interval_milliseconds_both** (`object`) - Interval Milliseconds Both (Integer, String)
      - **interval_milliseconds_min_tx** (`object`) - Interval Milliseconds Min TX (Integer, String)
      - **interval_milliseconds_min_rx** (`object`) - Interval Milliseconds Min RX (Integer, String)
      - **interval_milliseconds_multiplier** (`object`) - Interval Milliseconds Multiplier (Integer, String)
      - **interval_microseconds** (`boolean`) - Interval Microseconds (Boolean)
      - **interval_microseconds_both** (`object`) - Interval Microseconds Both (Integer, String)
      - **interval_microseconds_min_tx** (`object`) - Interval Microseconds Min TX (Integer, String)
      - **interval_microseconds_min_rx** (`object`) - Interval Microseconds Min RX (Integer, String)
      - **interval_microseconds_multiplier** (`object`) - Interval Microseconds Multiplier (Integer, String)
      - **authentication_md5_keychain** (`string`) - Authentication MD5 Keychain (String)
      - **authentication_meticulous_md5_keychain** (`string`) - Authentication Meticulous MD5 Keychain (String)
      - **authentication_meticulous_sha1_keychain** (`string`) - Authentication Meticulous Sha1 Keychain (String)
      - **authentication_sha1_keychain** (`string`) - Authentication Sha1 Keychain (String)
      - **dampening_half_time** (`object`) - Dampening Half Time (Integer, String)
      - **dampening_unsuppress_time** (`object`) - Dampening Unsuppress Time (Integer, String)
      - **dampening_suppress_time** (`object`) - Dampening Suppress Time (Integer, String)
      - **dampening_max_suppressing_time** (`object`) - Dampening Max Suppressing Time (Integer, String)
      - **dampening_threshold** (`object`) - Dampening Threshold (Integer, String)
      - **dampening_down_monitoring** (`boolean`) - Dampening Down Monitoring (Boolean)
    - **single_hop_templates** (`array`) - Single Hop Templates (List - Object)

Elements:
- name (required)
- echo
- interval_milliseconds_both
- interval_millise...
      - **name** (`string`) **(required)** - Name (String)
      - **echo** (`boolean`) - Echo (Boolean)
      - **interval_milliseconds_both** (`object`) - Interval Milliseconds Both (Integer, String)
      - **interval_milliseconds_min_tx** (`object`) - Interval Milliseconds Min TX (Integer, String)
      - **interval_milliseconds_min_rx** (`object`) - Interval Milliseconds Min RX (Integer, String)
      - **interval_milliseconds_multiplier** (`object`) - Interval Milliseconds Multiplier (Integer, String)
      - **interval_microseconds_min_tx** (`object`) - Interval Microseconds Min TX (Integer, String)
      - **interval_microseconds_min_rx** (`object`) - Interval Microseconds Min RX (Integer, String)
      - **authentication_md5_keychain** (`string`) - Authentication MD5 Keychain (String)
      - **authentication_meticulous_md5_keychain** (`string`) - Authentication Meticulous MD5 Keychain (String)
      - **authentication_meticulous_sha1_keychain** (`string`) - Authentication Meticulous Sha1 Keychain (String)
      - **authentication_sha1_keychain** (`string`) - Authentication Sha1 Keychain (String)
      - **dampening_half_time** (`object`) - Dampening Half Time (Integer, String)
      - **dampening_unsuppress_time** (`object`) - Dampening Unsuppress Time (Integer, String)
      - **dampening_suppress_time** (`object`) - Dampening Suppress Time (Integer, String)
      - **dampening_max_suppressing_time** (`object`) - Dampening Max Suppressing Time (Integer, String)
    - **ipv4_maps** (`array`) - Ipv4 Maps (List - Object)

Elements:
- destination_vrf
- destination_prefix (required)
- source_vrf
- source_prefix (req...
      - **destination_vrf** (`string`) - Destination VRF (String)
      - **destination_prefix** (`object`) **(required)** - Destination Prefix (String, String)
      - **source_vrf** (`string`) - Source VRF (String)
      - **source_prefix** (`object`) **(required)** - Source Prefix (String, String)
      - **template** (`string`) **(required)** - Template (String)
    - **ipv6_maps** (`array`) - IPv6 Maps (List - Object)

Elements:
- destination_vrf
- destination_prefix (required)
- source_vrf
- source_prefix (req...
      - **destination_vrf** (`string`) - Destination VRF (String)
      - **destination_prefix** (`object`) **(required)** - Destination Prefix (String, String)
      - **source_vrf** (`string`) - Source VRF (String)
      - **source_prefix** (`object`) **(required)** - Source Prefix (String, String)
      - **template** (`string`) **(required)** - Template (String)
    - **slow_timers** (`object`) - Slow Timers (Integer, String)
  - **cdp** (`object`) - CDP (Object)

Elements:
- holdtime
- timer
- run
- filter_tlv
- tlv_lists
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **timer** (`object`) - Timer (Integer, String)
    - **run** (`boolean`) - Run (Boolean)
    - **filter_tlv** (`string`) - Filter Tlv (String)
    - **tlv_lists** (`array`) - Tlv Lists (List - Object)

Elements:
- name (required)
- vtp_mgmt_domain
- cos
- duplex
- trust
- version
      - **name** (`string`) **(required)** - Name (String)
      - **vtp_mgmt_domain** (`boolean`) - Vtp MGMT Domain (Boolean)
      - **cos** (`boolean`) - CoS (Boolean)
      - **duplex** (`boolean`) - Duplex (Boolean)
      - **trust** (`boolean`) - Trust (Boolean)
      - **version** (`boolean`) - Version (Boolean)
  - **clock** (`object`) - Clock (Object)

Elements:
- calendar_valid
- summer_time
- timezone
- timezone_offset_hours
- timezone_offset_minutes
    - **calendar_valid** (`boolean`) - Calendar Valid (Boolean)
    - **summer_time** (`object`) - Summer Time (Object)

Elements:
- zone
- date
- recurring
      - **zone** (`string`) - Zone (String)
      - **date** (`object`) - Date (Object)

Elements:
- enable
- start_day
- start_month
- start_year
- start_time
- end_day
- end_month
- end_year
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **start_day** (`object`) - Start Day (Integer, String)
        - **start_month** (`object`) - Start Month (String, String)
        - **start_year** (`object`) - Start Year (Integer, String)
        - **start_time** (`string`) - Start Time (String)
        - **end_day** (`object`) - End Day (Integer, String)
        - **end_month** (`object`) - End Month (String, String)
        - **end_year** (`object`) - End Year (Integer, String)
        - **end_time** (`string`) - End Time (String)
        - **offset** (`object`) - Offset (Integer, String)
      - **recurring** (`object`) - Recurring (Object)

Elements:
- enable
- start_week
- start_weekday
- start_month
- start_time
- end_week
- end_weekday
...
        - **enable** (`boolean`) - Enable (Boolean)
        - **start_week** (`object`) - Start Week (Integer, String, String)
        - **start_weekday** (`object`) - Start Weekday (String, String)
        - **start_month** (`object`) - Start Month (String, String)
        - **start_time** (`string`) - Start Time (String)
        - **end_week** (`object`) - End Week (Integer, String, String)
        - **end_weekday** (`object`) - End Weekday (String, String)
        - **end_month** (`object`) - End Month (String, String)
        - **end_time** (`string`) - End Time (String)
        - **offset** (`object`) - Offset (Integer, String)
    - **timezone** (`string`) - Timezone (String)
    - **timezone_offset_hours** (`object`) - Timezone Offset Hours (Integer, String)
    - **timezone_offset_minutes** (`object`) - Timezone Offset Minutes (Integer, String)
  - **community_lists** (`object`) - Community Lists (Object)

Elements:
- expanded
- standard
    - **expanded** (`array`) - Expanded (List - Object)

Elements:
- name (required)
- entries
      - **name** (`string`) **(required)** - Name (String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- action (required)
- regex (required)
        - **action** (`object`) **(required)** - Action (String, String)
        - **regex** (`string`) **(required)** - Regex (String)
    - **standard** (`array`) - Standard (List - Object)

Elements:
- name (required)
- entries
      - **name** (`string`) **(required)** - Name (String)
      - **entries** (`array`) - Entries (List - Object)

Elements:
- action (required)
- communities (required)
        - **action** (`object`) **(required)** - Action (String, String)
        - **communities** (`object`) **(required)** - Communities (Array, String)
  - **crypto** (`object`) - Crypto (Object)

Elements:
- ipsec_profiles
- ipsec_transform_sets
- ikev2
- pki
- engine
    - **ipsec_profiles** (`array`) - Ipsec Profiles (List - Object)

Elements:
- name (required)
- set_ikev2_profile
- set_isakmp_profile
- set_pfs_group
- s...
      - **name** (`string`) **(required)** - Name (String)
      - **set_ikev2_profile** (`string`) - Set Ikev2 Profile (String)
      - **set_isakmp_profile** (`string`) - Set Isakmp Profile (String)
      - **set_pfs_group** (`object`) - Set Pfs Group (String, String)
      - **set_security_association_lifetime_seconds** (`object`) - Set Security Association Lifetime Seconds (Integer, String)
      - **set_security_association_lifetime_seconds_legacy** (`object`) - Set Security Association Lifetime Seconds Legacy (Integer, String)
      - **set_transform_set** (`array`) - Set Transform Set (List - String)
    - **ipsec_transform_sets** (`array`) - Ipsec Transform Sets (List - Object)

Elements:
- name (required)
- esp (required)
- esp_hmac (required)
- mode_tunnel
      - **name** (`string`) **(required)** - Name (String)
      - **esp** (`object`) **(required)** - Esp (String, String)
      - **esp_hmac** (`object`) **(required)** - Esp Hmac (String, String)
      - **mode_tunnel** (`boolean`) - Mode Tunnel (Boolean)
    - **ikev2** (`object`) - Ikev2 (Object)

Elements:
- nat_keepalive
- dpd_interval
- dpd_query
- dpd_retry
- http_url_certificate_lookup
- profile...
      - **nat_keepalive** (`object`) - Nat Keepalive (Integer, String)
      - **dpd_interval** (`object`) - Dpd Interval (Integer, String)
      - **dpd_query** (`object`) - Dpd Query (String, String)
      - **dpd_retry** (`object`) - Dpd Retry (Integer, String)
      - **http_url_certificate_lookup** (`boolean`) - Http Url Certificate Lookup (Boolean)
      - **profiles** (`array`) - Profiles (List - Object)

Elements:
- name (required)
- authentication_local_pre_share
- authentication_remote_pre_share...
        - **name** (`string`) **(required)** - Name (String)
        - **authentication_local_pre_share** (`boolean`) - Authentication Local Pre Share (Boolean)
        - **authentication_remote_pre_share** (`boolean`) - Authentication Remote Pre Share (Boolean)
        - **config_exchange_request** (`boolean`) - Config Exchange Request (Boolean)
        - **description** (`string`) - Description (String)
        - **dpd_interval** (`object`) - Dpd Interval (Integer, String)
        - **dpd_query** (`object`) - Dpd Query (String, String)
        - **dpd_retry** (`object`) - Dpd Retry (Integer, String)
        - **identity_local_address** (`object`) - Identity Local Address (String, String)
        - **identity_local_key_id** (`string`) - IDentity Local Key ID (String)
        - **ivrf** (`string`) - Ivrf (String)
        - **keyring_local** (`string`) - Keyring Local (String)
        - **lifetime** (`object`) - Lifetime (Integer, String)
        - **match_address_local_interface_loopback** (`array`) - Match Address Local Interface Loopback (List - Object)

Elements:
- loopback_number (required)
          - **loopback_number** (`object`) **(required)** - Loopback Number (Integer, String)
        - **match_address_local_interface_loopback_legacy** (`object`) - Match Address Local Interface Loopback Legacy (Integer, String)
        - **match_address_local_ip** (`object`) - Match Address Local IP (String, String)
        - **match_fvrf** (`string`) - Match Fvrf (String)
        - **match_fvrf_any** (`boolean`) - Match Fvrf Any (Boolean)
        - **match_identity_remote_ipv4_addresses** (`array`) - Match Identity Remote Ipv4 Addresses (List - Object)

Elements:
- address (required)
- mask
          - **address** (`object`) **(required)** - Address (String, String)
          - **mask** (`object`) - Mask (String, String)
        - **match_identity_remote_ipv6_prefixes** (`array`) - Match Identity Remote IPv6 Prefixes (List - String)
        - **match_identity_remote_keys** (`array`) - Match Identity Remote Keys (List - String)
        - **match_inbound_only** (`boolean`) - Match Inbound Only (Boolean)
      - **keyrings** (`array`) - Keyrings (List - Object)

Elements:
- name (required)
- peers
        - **name** (`string`) **(required)** - Name (String)
        - **peers** (`array`) - Peers (List - Object)

Elements:
- name (required)
- description
- hostname
- identity_address
- identity_email_domain
-...
          - **name** (`string`) **(required)** - Name (String)
          - **description** (`string`) - Description (String)
          - **hostname** (`string`) - Hostname (String)
          - **identity_address** (`object`) - Identity Address (String, String)
          - **identity_email_domain** (`string`) - Identity Email Domain (String)
          - **identity_email_name** (`string`) - Identity Email Name (String)
          - **identity_fqdn_domain** (`string`) - Identity FQDN Domain (String)
          - **identity_fqdn_name** (`string`) - Identity FQDN Name (String)
          - **identity_key_id** (`string`) - IDentity Key ID (String)
          - **ipv4_address** (`object`) - Ipv4 Address (String, String)
          - **ipv4_mask** (`object`) - Ipv4 Mask (String, String)
          - **ipv6_prefix** (`string`) - IPv6 Prefix (String)
          - **pre_shared_key** (`string`) - Pre Shared Key (String)
          - **pre_shared_key_encryption** (`object`) - Pre Shared Key Encryption (String, String)
          - **pre_shared_key_local** (`string`) - Pre Shared Key Local (String)
          - **pre_shared_key_local_encryption** (`object`) - Pre Shared Key Local Encryption (String, String)
          - **pre_shared_key_remote** (`string`) - Pre Shared Key Remote (String)
          - **pre_shared_key_remote_encryption** (`object`) - Pre Shared Key Remote Encryption (String, String)
      - **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- proposals (required)
- device
- match_address_local_ip
- match_f...
        - **name** (`string`) **(required)** - Name (String)
        - **proposals** (`array`) **(required)** - Proposals (List - String)
        - **device** (`string`) - Device (String)
        - **match_address_local_ip** (`array`) - Match Address Local IP (List - String)
        - **match_fvrf** (`string`) - Match Fvrf (String)
        - **match_fvrf_any** (`boolean`) - Match Fvrf Any (Boolean)
        - **match_inbound_only** (`boolean`) - Match Inbound Only (Boolean)
      - **proposals** (`array`) - Proposals (List - Object)

Elements:
- name (required)
- encryption
- group
- integrity
- prf
        - **name** (`string`) **(required)** - Name (String)
        - **encryption** (`object`) - Encryption (Array, String)
        - **group** (`object`) - Group (Array, String)
        - **integrity** (`object`) - Integrity (Array, String)
        - **prf** (`object`) - Prf (Array, String)
    - **pki** (`object`) - PKI (Object)

Elements:
- trustpoints
      - **trustpoints** (`array`) - Trustpoints (List - Object)

Elements:
- id (required)
- enrollment_mode_ra
- enrollment_pkcs12
- enrollment_selfsigned
...
        - **id** (`string`) **(required)** - ID (String)
        - **enrollment_mode_ra** (`boolean`) - Enrollment Mode RA (Boolean)
        - **enrollment_pkcs12** (`boolean`) - Enrollment Pkcs12 (Boolean)
        - **enrollment_selfsigned** (`boolean`) - Enrollment Selfsigned (Boolean)
        - **enrollment_terminal** (`boolean`) - Enrollment Terminal (Boolean)
        - **hash** (`object`) - Hash (String, String)
        - **revocation_check** (`object`) - Revocation Check (Array, String)
        - **rsakeypair** (`string`) - Rsakeypair (String)
        - **source_interface** (`string`) - Source Interface (String)
        - **subject_name** (`string`) - Subject Name (String)
        - **usage** (`object`) - Usage (String, String)
    - **engine** (`object`) - Engine (Object)

Elements:
- compliance_shield_disable
      - **compliance_shield_disable** (`boolean`) - Compliance Shield Disable (Boolean)
  - **cts** (`object`) - Cts (Object)

Elements:
- authorization_list
- role_based_enforcement
- role_based_enforcement_logging_interval
- role_b...
    - **authorization_list** (`string`) - Authorization List (String)
    - **role_based_enforcement** (`boolean`) - Role Based Enforcement (Boolean)
    - **role_based_enforcement_logging_interval** (`object`) - Role Based Enforcement Logging Interval (Integer, String)
    - **role_based_enforcement_vlans** (`object`) - Role Based Enforcement Vlans (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
    - **role_based_permissions_default_acl_name** (`object`) - Role Based Permissions Default ACL Name (Array, String)
    - **sgt** (`object`) - SGT (Integer, String)
    - **sxp_connection_peers_ipv4** (`array`) - Sxp Connection Peers Ipv4 (List - Object)

Elements:
- ip (required)
- vrf
- connection_mode
- hold_time
- max_time
- op...
      - **ip** (`object`) **(required)** - IP (String, String)
      - **vrf** (`string`) - VRF (String)
      - **connection_mode** (`object`) - Connection Mode (String, String)
      - **hold_time** (`object`) - Hold Time (Integer, String)
      - **max_time** (`object`) - Max Time (Integer, String)
      - **option** (`object`) - Option (String, String)
      - **password** (`object`) - Password (String, String)
      - **source_ip** (`object`) - Source IP (String, String)
    - **sxp_default_password** (`string`) - Sxp Default Password (String)
    - **sxp_default_password_type** (`object`) - Sxp Default Password Type (String, String)
    - **sxp** (`boolean`) - Sxp (Boolean)
    - **sxp_listener_hold_max_time** (`object`) - Sxp Listener Hold Max Time (Integer, String)
    - **sxp_listener_hold_min_time** (`object`) - Sxp Listener Hold Min Time (Integer, String)
    - **sxp_retry_period** (`object`) - Sxp Retry Period (Integer, String)
    - **sxp_speaker_hold_time** (`object`) - Sxp Speaker Hold Time (Integer, String)
  - **device_sensor** (`object`) - Device Sensor (Object)

Elements:
- notify_all_changes
- dhcp_filter_lists
- lldp_filter_lists
- cdp_filter_lists
- filt...
    - **notify_all_changes** (`boolean`) - Notify All Changes (Boolean)
    - **dhcp_filter_lists** (`array`) - DHCP Filter Lists (List - Object)

Elements:
- name (required)
- option_name_class_identifier
- option_name_client_fqdn
...
      - **name** (`string`) **(required)** - Name (String)
      - **option_name_class_identifier** (`boolean`) - Option Name Class Identifier (Boolean)
      - **option_name_client_fqdn** (`boolean`) - Option Name Client FQDN (Boolean)
      - **option_name_client_identifier** (`boolean`) - Option Name Client Identifier (Boolean)
      - **option_name_default_ip_ttl** (`boolean`) - Option Name Default IP TTL (Boolean)
      - **option_name_host_name** (`boolean`) - Option Name Host Name (Boolean)
      - **option_name_parameter_request_list** (`boolean`) - Option Name Parameter Request List (Boolean)
      - **option_name_requested_address** (`boolean`) - Option Name Requested Address (Boolean)
    - **lldp_filter_lists** (`array`) - LLDP Filter Lists (List - Object)

Elements:
- name (required)
- tlv_name_port_description
- tlv_name_port_id
- tlv_name...
      - **name** (`string`) **(required)** - Name (String)
      - **tlv_name_port_description** (`boolean`) - Tlv Name Port Description (Boolean)
      - **tlv_name_port_id** (`boolean`) - Tlv Name Port ID (Boolean)
      - **tlv_name_system_description** (`boolean`) - Tlv Name System Description (Boolean)
      - **tlv_name_system_capabilities** (`boolean`) - Tlv Name System Capabilities (Boolean)
      - **tlv_name_system_name** (`boolean`) - Tlv Name System Name (Boolean)
    - **cdp_filter_lists** (`array`) - CDP Filter Lists (List - Object)

Elements:
- name (required)
- tlv_name_device_name
- tlv_name_address_type
- tlv_name_...
      - **name** (`string`) **(required)** - Name (String)
      - **tlv_name_device_name** (`boolean`) - Tlv Name Device Name (Boolean)
      - **tlv_name_address_type** (`boolean`) - Tlv Name Address Type (Boolean)
      - **tlv_name_port_id_type** (`boolean`) - Tlv Name Port ID Type (Boolean)
      - **tlv_name_capabilities_type** (`boolean`) - Tlv Name Capabilities Type (Boolean)
      - **tlv_name_platform_type** (`boolean`) - Tlv Name Platform Type (Boolean)
    - **filter_spec_cdp_includes** (`object`) - Filter Spec CDP Includes (Array, String)
    - **filter_spec_cdp_excludes** (`object`) - Filter Spec CDP Excludes (Array, String)
    - **filter_spec_dhcp_includes** (`object`) - Filter Spec DHCP Includes (Array, String)
    - **filter_spec_dhcp_excludes** (`object`) - Filter Spec DHCP Excludes (Array, String)
    - **filter_spec_lldp_includes** (`object`) - Filter Spec LLDP Includes (Array, String)
    - **filter_spec_lldp_excludes** (`object`) - Filter Spec LLDP Excludes (Array, String)
  - **device_tracking** (`object`) - Device Tracking (Object)

Elements:
- logging_theft
- tracking_auto_source_fallback_ipv4
- tracking_auto_source_fallback...
    - **logging_theft** (`boolean`) - Logging Theft (Boolean)
    - **tracking_auto_source_fallback_ipv4** (`object`) - Tracking Auto Source Fallback Ipv4 (String, String)
    - **tracking_auto_source_fallback_mask** (`object`) - Tracking Auto Source Fallback Mask (String, String)
    - **tracking_auto_source_fallback_override** (`boolean`) - Tracking Auto Source Fallback Override (Boolean)
    - **tracking_retry_interval** (`object`) - Tracking Retry Interval (Integer, String)
    - **binding_reachable_lifetime** (`object`) - Binding Reachable Lifetime (Integer, String)
    - **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- trusted_port
- device_role
- device_role_node_legacy
- device_ro...
      - **name** (`string`) **(required)** - Name (String)
      - **trusted_port** (`boolean`) - Trusted Port (Boolean)
      - **device_role** (`object`) - Device Role (String, String)
      - **device_role_node_legacy** (`boolean`) - Device Role Node Legacy (Boolean)
      - **device_role_switch_legacy** (`boolean`) - Device Role Switch Legacy (Boolean)
      - **device_role_router_legacy** (`boolean`) - Device Role Router Legacy (Boolean)
      - **data_glean_log_only** (`boolean`) - Data Glean Log Only (Boolean)
      - **data_glean_recovery_dhcp** (`boolean`) - Data Glean Recovery DHCP (Boolean)
      - **data_glean_recovery_ndp** (`boolean`) - Data Glean Recovery Ndp (Boolean)
      - **prefix_glean** (`boolean`) - Prefix Glean (Boolean)
      - **prefix_glean_only** (`boolean`) - Prefix Glean Only (Boolean)
      - **destination_glean_log_only** (`boolean`) - Destination Glean Log Only (Boolean)
      - **destination_glean_recovery_dhcp** (`boolean`) - Destination Glean Recovery DHCP (Boolean)
      - **protocol_arp** (`boolean`) - Protocol ARP (Boolean)
      - **protocol_arp_prefix_list** (`object`) - Protocol ARP Prefix List (String, String)
      - **protocol_dhcp4** (`boolean`) - Protocol Dhcp4 (Boolean)
      - **protocol_dhcp4_prefix_list** (`object`) - Protocol Dhcp4 Prefix List (String, String)
      - **protocol_dhcp6** (`boolean`) - Protocol Dhcp6 (Boolean)
      - **protocol_dhcp6_prefix_list** (`object`) - Protocol Dhcp6 Prefix List (String, String)
      - **protocol_ndp** (`boolean`) - Protocol Ndp (Boolean)
      - **protocol_ndp_prefix_list** (`object`) - Protocol Ndp Prefix List (String, String)
      - **tracking_enable** (`boolean`) - Tracking Enable (Boolean)
      - **tracking_enable_reachable_lifetime_seconds** (`object`) - Tracking Enable Reachable Lifetime Seconds (Integer, String)
      - **tracking_enable_reachable_lifetime_infinite** (`boolean`) - Tracking Enable Reachable Lifetime Infinite (Boolean)
      - **tracking_disable** (`boolean`) - Tracking Disable (Boolean)
      - **tracking_disable_stale_lifetime** (`object`) - Tracking Disable Stale Lifetime (String, String)
      - **limit_address_count** (`object`) - Limit Address Count (Integer, String)
      - **security_level_glean** (`boolean`) - Security Level Glean (Boolean)
      - **security_level_guard** (`boolean`) - Security Level Guard (Boolean)
      - **security_level_inspect** (`boolean`) - Security Level Inspect (Boolean)
      - **medium_type_wireless** (`boolean`) - Medium Type Wireless (Boolean)
  - **dhcp** (`object`) - DHCP (Object)

Elements:
- compatibility_suboption_link_selection
- compatibility_suboption_server_override
- relay_info...
    - **compatibility_suboption_link_selection** (`object`) - Compatibility Suboption Link Selection (String, String)
    - **compatibility_suboption_server_override** (`object`) - Compatibility Suboption Server Override (String, String)
    - **relay_information_trust_all** (`boolean`) - Relay Information Trust All (Boolean)
    - **relay_information_option_default** (`boolean`) - Relay Information Option Default (Boolean)
    - **relay_information_option_vpn** (`boolean`) - Relay Information Option VPN (Boolean)
    - **relay_bootp_ignore** (`boolean`) - Relay Bootp Ignore (Boolean)
    - **snooping** (`boolean`) - Snooping (Boolean)
    - **snooping_information_option** (`boolean`) - Snooping Information Option (Boolean)
    - **snooping_information_option_allow_untrusted** (`boolean`) - Snooping Information Option Allow Untrusted (Boolean)
    - **snooping_information_option_format_remote_id_hostname** (`boolean`) - Snooping Information Option Format Remote ID Hostname (Boolean)
    - **snooping_information_option_format_remote_id_string** (`string`) - Snooping Information Option Format Remote ID String (String)
    - **snooping_vlans** (`object`) - Snooping Vlans (Object)

Elements:
- ids
- ranges
      - **ids** (`object`) - Ids (Array, String)
      - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
  - **dhcp_pools** (`array`) - DHCP Pools (List - Object)

Elements:
- name (required)
- vrf
- domain_name
- bootfile
- client_name
- network_number
- ...
    - **name** (`string`) **(required)** - Name (String)
    - **vrf** (`object`) - VRF (String, String)
    - **domain_name** (`object`) - Domain Name (String, String)
    - **bootfile** (`object`) - Bootfile (String, String)
    - **client_name** (`object`) - Client Name (String, String)
    - **network_number** (`object`) - Network Number (String, String)
    - **network_mask** (`object`) - Network Mask (String, String)
    - **secondary_networks** (`array`) - Secondary Networks (List - Object)

Elements:
- number (required)
- mask (required)
      - **number** (`object`) **(required)** - Number (String, String)
      - **mask** (`object`) **(required)** - Mask (String, String)
    - **host_number** (`object`) - Host Number (String, String)
    - **host_mask** (`object`) - Host Mask (String, String)
    - **default_routers** (`object`) - Default Routers (Array, String)
    - **dns_servers** (`object`) - DNS Servers (Array, String)
    - **next_servers** (`object`) - Next Servers (Array, String)
    - **lease_days** (`object`) - Lease Days (Integer, String)
    - **lease_hours** (`object`) - Lease Hours (Integer, String)
    - **lease_minutes** (`object`) - Lease Minutes (Integer, String)
    - **lease_infinite** (`boolean`) - Lease Infinite (Boolean)
    - **utilization_mark_high** (`object`) - Utilization Mark High (Integer, String)
    - **utilization_mark_high_log** (`boolean`) - Utilization Mark High Log (Boolean)
    - **utilization_mark_low** (`object`) - Utilization Mark Low (Integer, String)
    - **utilization_mark_low_log** (`boolean`) - Utilization Mark Low Log (Boolean)
    - **subnet_prefix_length** (`object`) - Subnet Prefix Length (Integer, String)
    - **options** (`array`) - Options (List - Object)

Elements:
- option_code (required)
- ascii
- hex
- ip
- ip_legacy
      - **option_code** (`object`) **(required)** - Option Code (Integer, String)
      - **ascii** (`object`) - ASCII (String, String)
      - **hex** (`object`) - Hex (String, String)
      - **ip** (`object`) - IP (Array, String)
      - **ip_legacy** (`object`) - IP Legacy (Array, String)
  - **policy** (`object`) - Policy (Object)

Elements:
- class_maps
- policy_maps
    - **class_maps** (`array`) - Class Maps (List - Object)

Elements:
- name (required)
- type
- subscriber
- prematch
- match
- description
      - **name** (`string`) **(required)** - Name (String)
      - **type** (`object`) - Type (String, String)
      - **subscriber** (`boolean`) - Subscriber (Boolean)
      - **prematch** (`object`) - Prematch (String, String)
      - **match** (`object`) - Match (Object)

Elements:
- authorization_status_authorized
- authorization_status_unauthorized
- result_type_aaa_timeou...
        - **authorization_status_authorized** (`boolean`) - Authorization Status Authorized (Boolean)
        - **authorization_status_unauthorized** (`boolean`) - Authorization Status Unauthorized (Boolean)
        - **result_type_aaa_timeout** (`boolean`) - Result Type AAA Timeout (Boolean)
        - **result_type_success** (`boolean`) - Result Type Success (Boolean)
        - **activated_service_templates** (`object`) - Activated Service Templates (Array, String)
        - **authorizing_method_priority_greater_than** (`object`) - Authorizing Method Priority Greater Than (Array, String)
        - **method_dot1x** (`boolean`) - Method Dot1X (Boolean)
        - **result_type_method_dot1x_authoritative** (`boolean`) - Result Type Method Dot1X Authoritative (Boolean)
        - **result_type_method_dot1x_agent_not_found** (`boolean`) - Result Type Method Dot1X Agent Not Found (Boolean)
        - **result_type_method_dot1x_method_timeout** (`boolean`) - Result Type Method Dot1X Method Timeout (Boolean)
        - **method_mab** (`boolean`) - Method Mab (Boolean)
        - **result_type_method_mab_authoritative** (`boolean`) - Result Type Method Mab Authoritative (Boolean)
        - **dscp** (`object`) - DSCP (Array, Array, String)
        - **access_groups** (`object`) - Access Groups (Array, String)
        - **access_groups_legacy** (`object`) - Access Groups Legacy (Array, String)
        - **ip_dscp** (`object`) - IP DSCP (Array, String)
        - **ip_precedence** (`object`) - IP Precedence (Array, String)
        - **protocols** (`object`) - Protocols (Array, String)
        - **class_maps** (`object`) - Class Maps (Array, String)
      - **description** (`string`) - Description (String)
    - **policy_maps** (`array`) - Policy Maps (List - Object)

Elements:
- name (required)
- type
- subscriber
- description
- classes
- events
      - **name** (`string`) **(required)** - Name (String)
      - **type** (`object`) - Type (String, String)
      - **subscriber** (`boolean`) - Subscriber (Boolean)
      - **description** (`string`) - Description (String)
      - **classes** (`array`) - Classes (List - Object)

Elements:
- name (required)
- type
- action
- log
- parameter_map
- actions
        - **name** (`string`) **(required)** - Name (String)
        - **type** (`object`) - Type (String, String)
        - **action** (`object`) - Action (String, String)
        - **log** (`boolean`) - Log (Boolean)
        - **parameter_map** (`string`) - Parameter Map (String)
        - **actions** (`array`) - Actions (List - Object)

Elements:
- type
- bandwidth_bits
- bandwidth_percent
- bandwidth_remaining_option
- bandwidth_...
          - **type** (`object`) - Type (String, String)
          - **bandwidth_bits** (`object`) - Bandwidth Bits (Integer, String)
          - **bandwidth_percent** (`object`) - Bandwidth Percent (Integer, String)
          - **bandwidth_remaining_option** (`object`) - Bandwidth Remaining Option (String, String)
          - **bandwidth_remaining_percent** (`object`) - Bandwidth Remaining Percent (Integer, String)
          - **bandwidth_remaining_ratio** (`object`) - Bandwidth Remaining Ratio (Integer, String)
          - **priority_level** (`object`) - Priority Level (Integer, String)
          - **priority_burst** (`object`) - Priority Burst (Integer, String)
          - **queue_limit** (`object`) - Queue Limit (Integer, String)
          - **queue_limit_type** (`object`) - Queue Limit Type (String)
          - **shape_average_bit_rate** (`object`) - Shape Average Bit Rate (Integer, String)
          - **shape_average_bits_per_interval_sustained** (`object`) - Shape Average Bits Per Interval Sustained (Integer, String)
          - **shape_average_bits_per_interval_excess** (`object`) - Shape Average Bits Per Interval Excess (Integer, String)
          - **shape_average_percent** (`object`) - Shape Average Percent (Integer, String)
          - **shape_average_burst_size_sustained** (`object`) - Shape Average Burst Size Sustained (Integer, String)
          - **shape_average_ms** (`boolean`) - Shape Average MS (Boolean)
          - **police_target_bitrate_conform_transmit** (`boolean`) - Police Target Bitrate Conform Transmit (Boolean)
          - **police_target_bitrate_exceed_transmit** (`boolean`) - Police Target Bitrate Exceed Transmit (Boolean)
          - **police_target_bitrate** (`object`) - Police Target Bitrate (Integer, String)
          - **police_target_bitrate_conform_burst_byte** (`object`) - Police Target Bitrate Conform Burst Byte (Integer, String)
          - **police_target_bitrate_excess_burst_byte** (`object`) - Police Target Bitrate Excess Burst Byte (Integer, String)
          - **police_target_bitrate_exceed_drop** (`boolean`) - Police Target Bitrate Exceed Drop (Boolean)
          - **police_cir** (`object`) - Police Cir (Integer, String)
          - **police_bc** (`object`) - Police Bc (Integer, String)
          - **police_be** (`object`) - Police Be (Integer, String)
          - **police_pir** (`object`) - Police Pir (Integer, String)
          - **police_pir_be** (`object`) - Police Pir Be (Integer, String)
          - **police_cir_conform_transmit** (`boolean`) - Police Cir Conform Transmit (Boolean)
          - **police_cir_exceed_drop** (`boolean`) - Police Cir Exceed Drop (Boolean)
          - **police_rate_percent** (`object`) - Police Rate Percent (Integer, String)
          - **queue_buffers_ratio** (`object`) - Queue Buffers Ratio (Integer, String)
          - **set_dscp** (`object`) - Set DSCP (String, Integer, String)
          - **service_policy** (`object`) - Service Policy (String, String)
      - **events** (`array`) - Events (List - Object)

Elements:
- name (required)
- event_type
- match_type
- classes
        - **name** (`string`) **(required)** - Name (String)
        - **event_type** (`object`) - Event Type (String, String)
        - **match_type** (`object`) - Match Type (String, String)
        - **classes** (`array`) - Classes (List - Object)

Elements:
- number (required)
- class (required)
- execution_type
- actions
          - **number** (`object`) **(required)** - Number (Integer, String)
          - **class** (`string`) **(required)** - Class (String)
          - **execution_type** (`object`) - Execution Type (String, String)
          - **actions** (`array`) - Actions (List - Object)

Elements:
- number (required)
- pause_reauthentication
- authorize
- terminate_config
- activat...
            - **number** (`object`) **(required)** - Number (Integer, String)
            - **pause_reauthentication** (`boolean`) - Pause Reauthentication (Boolean)
            - **authorize** (`boolean`) - Authorize (Boolean)
            - **terminate_config** (`object`) - Terminate Config (String, String, String)
            - **activate_service_template_config_service_template** (`string`) - Activate Service Template Config Service Template (String)
            - **activate_service_template_config_aaa_list** (`string`) - Activate Service Template Config AAA List (String)
            - **activate_service_template_config_precedence** (`object`) - Activate Service Template Config Precedence (Integer, String)
            - **activate_service_template_config_replace_all** (`boolean`) - Activate Service Template Config Replace All (Boolean)
            - **activate_interface_template** (`string`) - Activate Interface Template (String)
            - **activate_policy_type_control_subscriber** (`string`) - Activate Policy Type Control Subscriber (String)
            - **deactivate_interface_template** (`string`) - Deactivate Interface Template (String)
            - **deactivate_service_template** (`string`) - Deactivate Service Template (String)
            - **deactivate_policy_type_control_subscriber** (`string`) - Deactivate Policy Type Control Subscriber (String)
            - **authenticate_using_method** (`object`) - Authenticate Using Method (String, String)
            - **authenticate_using_retries** (`object`) - Authenticate Using Retries (Integer, String)
            - **authenticate_using_retry_time** (`object`) - Authenticate Using Retry Time (Integer, String)
            - **authenticate_using_priority** (`object`) - Authenticate Using Priority (Integer, String)
            - **authenticate_using_aaa_config** (`boolean`) - Authenticate Using AAA Config (Boolean)
            - **authenticate_using_authc_list** (`string`) - Authenticate Using Authc List (String)
            - **authenticate_using_authz_list** (`string`) - Authenticate Using Authz List (String)
            - **authenticate_using_aaa_authc_list_legacy** (`string`) - Authenticate Using AAA Authc List Legacy (String)
            - **authenticate_using_aaa_authz_list_legacy** (`string`) - Authenticate Using AAA Authz List Legacy (String)
            - **authenticate_using_both** (`boolean`) - Authenticate Using Both (Boolean)
            - **authenticate_using_parameter_map** (`string`) - Authenticate Using Parameter Map (String)
            - **replace** (`boolean`) - Replace (Boolean)
            - **restrict** (`boolean`) - Restrict (Boolean)
            - **clear_session** (`boolean`) - Clear Session (Boolean)
            - **clear_authenticated_data_hosts_on_port** (`boolean`) - Clear Authenticated Data Hosts On Port (Boolean)
            - **protect** (`boolean`) - Protect (Boolean)
            - **err_disable** (`boolean`) - Err Disable (Boolean)
            - **resume_reauthentication** (`boolean`) - Resume Reauthentication (Boolean)
            - **authentication_restart** (`object`) - Authentication Restart (Integer, String)
            - **set_domain** (`object`) - Set Domain (String, String)
            - **unauthorize** (`boolean`) - Unauthorize (Boolean)
            - **notify** (`boolean`) - Notify (Boolean)
            - **set_timer_name** (`string`) - Set Timer Name (String)
            - **set_timer_value** (`object`) - Set Timer Value (Integer, String)
            - **map_attribute_to_service_table** (`string`) - Map Attribute To Service Table (String)
  - **dot1x** (`object`) - Dot1X (Object)

Elements:
- auth_fail_eapol
- credentials
- critical_eapol
- critical_eapol_block
- critical_eapol_confi...
    - **auth_fail_eapol** (`boolean`) - Auth Fail Eapol (Boolean)
    - **credentials** (`array`) - Credentials (List - Object)

Elements:
- profile_name (required)
- description
- username
- password_type
- password
- p...
      - **profile_name** (`string`) **(required)** - Profile Name (String)
      - **description** (`string`) - Description (String)
      - **username** (`string`) - Username (String)
      - **password_type** (`object`) - Password Type (String, String)
      - **password** (`string`) - Password (String)
      - **pki_trustpoint** (`string`) - PKI Trustpoint (String)
      - **anonymous_id** (`string`) - Anonymous ID (String)
    - **critical_eapol** (`boolean`) - Critical Eapol (Boolean)
    - **critical_eapol_block** (`boolean`) - Critical Eapol Block (Boolean)
    - **critical_eapol_config_block** (`boolean`) - Critical Eapol Config Block (Boolean)
    - **critical_recovery_delay** (`object`) - Critical Recovery Delay (Integer, String)
    - **guest_vlan_supplicant** (`boolean`) - Guest Vlan Supplicant (Boolean)
    - **test_timeout** (`object`) - Test Timeout (Integer, String)
    - **logging_verbose** (`boolean`) - Logging Verbose (Boolean)
    - **supplicant_controlled_transient** (`boolean`) - Supplicant Controlled Transient (Boolean)
    - **supplicant_force_multicast** (`boolean`) - Supplicant Force Multicast (Boolean)
    - **system_auth_control** (`boolean`) - System Auth Control (Boolean)
  - **eem** (`object`) - Eem (Object)

Elements:
- environment_variables
- session_cli_username
- session_cli_username_privilege
- history_size_e...
    - **environment_variables** (`array`) - Environment Variables (List - Object)

Elements:
- name (required)
- value (required)
      - **name** (`string`) **(required)** - Name (String)
      - **value** (`string`) **(required)** - Value (String)
    - **session_cli_username** (`string`) - Session CLI Username (String)
    - **session_cli_username_privilege** (`object`) - Session CLI Username Privilege (Integer, String)
    - **history_size_events** (`object`) - History Size Events (Integer, String)
    - **history_size_traps** (`object`) - History Size Traps (Integer, String)
    - **directory_user_policy** (`string`) - Directory User Policy (String)
    - **scheduler_applet_thread_class** (`object`) - Scheduler Applet Thread Class (Object)

Elements:
- classes (required)
- number (required)
      - **classes** (`object`) **(required)** - Classes (Array, String)
      - **number** (`object`) **(required)** - Number (Integer, String)
    - **detector_routing_bootup_delay** (`object`) - Detector Routing Bootup Delay (Number, String)
    - **applets** (`array`) - Applets (List - Object)

Elements:
- name (required)
- authorization
- class
- description
- event
- actions
      - **name** (`string`) **(required)** - Name (String)
      - **authorization** (`object`) - Authorization (String, String)
      - **class** (`string`) - Class (String)
      - **description** (`string`) - Description (String)
      - **event** (`object`) - Event (Object)

Elements:
- timer_watchdog
- syslog
- timer_cron
- cli
        - **timer_watchdog** (`object`) - Timer Watchdog (Object)

Elements:
- time (required)
- name
- maxrun
- ratelimit
          - **time** (`object`) **(required)** - Time (Integer, String)
          - **name** (`string`) - Name (String)
          - **maxrun** (`object`) - Maxrun (Integer, String)
          - **ratelimit** (`object`) - Ratelimit (Integer, String)
        - **syslog** (`object`) - Syslog (Object)

Elements:
- pattern (required)
- maxrun
- occurs
- ratelimit
- period
          - **pattern** (`string`) **(required)** - Pattern (String)
          - **maxrun** (`object`) - Maxrun (Integer, String)
          - **occurs** (`object`) - Occurs (Integer, String)
          - **ratelimit** (`object`) - Ratelimit (Number, String)
          - **period** (`object`) - Period (Number, String)
        - **timer_cron** (`object`) - Timer Cron (Object)

Elements:
- cron_entry (required)
- name
- maxrun
- ratelimit
          - **cron_entry** (`string`) **(required)** - Cron Entry (String)
          - **name** (`string`) - Name (String)
          - **maxrun** (`object`) - Maxrun (Integer, String)
          - **ratelimit** (`object`) - Ratelimit (Integer, String)
        - **cli** (`object`) - CLI (Object)

Elements:
- pattern (required)
- sync
- skip
          - **pattern** (`string`) **(required)** - Pattern (String)
          - **sync** (`object`) - Sync (String, String)
          - **skip** (`object`) - Skip (String, String)
      - **actions** (`array`) - Actions (List - Object)

Elements:
- sequence (required)
- cli_command
- set
- foreach
- string_trim
- string_first
- if...
        - **sequence** (`object`) **(required)** - Sequence (Integer, String)
        - **cli_command** (`string`) - CLI Command (String)
        - **set** (`object`) - Set (Object)

Elements:
- variable_name (required)
- variable_value (required)
          - **variable_name** (`string`) **(required)** - Variable Name (String)
          - **variable_value** (`string`) **(required)** - Variable Value (String)
        - **foreach** (`object`) - Foreach (Object)

Elements:
- loop_variable (required)
- list_variable (required)
- delimiter (required)
          - **loop_variable** (`string`) **(required)** - Loop Variable (String)
          - **list_variable** (`string`) **(required)** - List Variable (String)
          - **delimiter** (`string`) **(required)** - Delimiter (String)
        - **string_trim** (`string`) - String Trim (String)
        - **string_first** (`object`) - String First (Object)

Elements:
- string (required)
- substring (required)
          - **string** (`string`) **(required)** - String (String)
          - **substring** (`string`) **(required)** - Substring (String)
        - **if_statement** (`object`) - If Statement (Object)

Elements:
- operand1 (required)
- operator (required)
- operand2 (required)
          - **operand1** (`string`) **(required)** - Operand1 (String)
          - **operator** (`object`) **(required)** - Operator (String, String)
          - **operand2** (`string`) **(required)** - Operand2 (String)
        - **else_statement** (`boolean`) - Else Statement (Boolean)
        - **end_statement** (`boolean`) - End Statement (Boolean)
        - **regexp** (`object`) - Regexp (Object)

Elements:
- pattern (required)
- input (required)
- match_variable
- submatch1
- submatch2
- submatch3
          - **pattern** (`string`) **(required)** - Pattern (String)
          - **input** (`string`) **(required)** - Input (String)
          - **match_variable** (`string`) - Match Variable (String)
          - **submatch1** (`string`) - Submatch1 (String)
          - **submatch2** (`string`) - Submatch2 (String)
          - **submatch3** (`string`) - Submatch3 (String)
        - **wait** (`object`) - Wait (Integer, String)
        - **continue_statement** (`boolean`) - Continue Statement (Boolean)
        - **exit_statement** (`object`) - Exit Statement (Integer, String)
  - **errdisable** (`object`) - Errdisable (Object)

Elements:
- detect_cause
- flap_setting_cause
- recovery_interval
- recovery_cause
    - **detect_cause** (`object`) - Detect Cause (Object)

Elements:
- all
- arp_inspection
- bpduguard
- dhcp_rate_limit
- dtp_flap
- gbic_invalid
- inline...
      - **all** (`boolean`) - All (Boolean)
      - **arp_inspection** (`boolean`) - ARP Inspection (Boolean)
      - **bpduguard** (`boolean`) - Bpduguard (Boolean)
      - **dhcp_rate_limit** (`boolean`) - DHCP Rate Limit (Boolean)
      - **dtp_flap** (`boolean`) - Dtp Flap (Boolean)
      - **gbic_invalid** (`boolean`) - Gbic Invalid (Boolean)
      - **inline_power** (`boolean`) - Inline Power (Boolean)
      - **l2ptguard** (`boolean`) - L2Ptguard (Boolean)
      - **link_flap** (`boolean`) - Link Flap (Boolean)
      - **loopback** (`boolean`) - Loopback (Boolean)
      - **mlacp_minlink** (`boolean`) - Mlacp Minlink (Boolean)
      - **pagp_flap** (`boolean`) - Pagp Flap (Boolean)
      - **pppoe_ia_rate_limit** (`boolean`) - Pppoe Ia Rate Limit (Boolean)
      - **security_violation_shutdown_vlan** (`boolean`) - Security Violation Shutdown Vlan (Boolean)
      - **sfp_config_mismatch** (`boolean`) - Sfp Config Mismatch (Boolean)
      - **small_frame** (`boolean`) - Small Frame (Boolean)
      - **loopdetect** (`boolean`) - Loopdetect (Boolean)
    - **flap_setting_cause** (`object`) - Flap Setting Cause (Object)

Elements:
- dtp_flap_max_flaps
- dtp_flap_time
- link_flap_max_flaps
- link_flap_time
- pag...
      - **dtp_flap_max_flaps** (`object`) - Dtp Flap Max Flaps (Integer, String)
      - **dtp_flap_time** (`object`) - Dtp Flap Time (Integer, String)
      - **link_flap_max_flaps** (`object`) - Link Flap Max Flaps (Integer, String)
      - **link_flap_time** (`object`) - Link Flap Time (Integer, String)
      - **pagp_flap_max_flaps** (`object`) - Pagp Flap Max Flaps (Integer, String)
      - **pagp_flap_time** (`object`) - Pagp Flap Time (Integer, String)
    - **recovery_interval** (`object`) - Recovery Interval (Integer, String)
    - **recovery_cause** (`object`) - Recovery Cause (Object)

Elements:
- all
- arp_inspection
- bpduguard
- channel_misconfig
- dhcp_rate_limit
- dtp_flap
-...
      - **all** (`boolean`) - All (Boolean)
      - **arp_inspection** (`boolean`) - ARP Inspection (Boolean)
      - **bpduguard** (`boolean`) - Bpduguard (Boolean)
      - **channel_misconfig** (`boolean`) - Channel Misconfig (Boolean)
      - **dhcp_rate_limit** (`boolean`) - DHCP Rate Limit (Boolean)
      - **dtp_flap** (`boolean`) - Dtp Flap (Boolean)
      - **gbic_invalid** (`boolean`) - Gbic Invalid (Boolean)
      - **inline_power** (`boolean`) - Inline Power (Boolean)
      - **l2ptguard** (`boolean`) - L2Ptguard (Boolean)
      - **link_flap** (`boolean`) - Link Flap (Boolean)
      - **link_monitor_failure** (`boolean`) - Link Monitor Failure (Boolean)
      - **loopback** (`boolean`) - Loopback (Boolean)
      - **mac_limit** (`boolean`) - MAC Limit (Boolean)
      - **mlacp_minlink** (`boolean`) - Mlacp Minlink (Boolean)
      - **mrp_miscabling** (`boolean`) - Mrp Miscabling (Boolean)
      - **oam_remote_failure** (`boolean`) - Oam Remote Failure (Boolean)
      - **pagp_flap** (`boolean`) - Pagp Flap (Boolean)
      - **port_mode_failure** (`boolean`) - Port Mode Failure (Boolean)
      - **pppoe_ia_rate_limit** (`boolean`) - Pppoe Ia Rate Limit (Boolean)
      - **psp** (`boolean`) - Psp (Boolean)
      - **psecure_violation** (`boolean`) - Psecure Violation (Boolean)
      - **security_violation** (`boolean`) - Security Violation (Boolean)
      - **sfp_config_mismatch** (`boolean`) - Sfp Config Mismatch (Boolean)
      - **small_frame** (`boolean`) - Small Frame (Boolean)
      - **storm_control** (`boolean`) - Storm Control (Boolean)
      - **udld** (`boolean`) - Udld (Boolean)
      - **unicast_flood** (`boolean`) - Unicast Flood (Boolean)
      - **vmps** (`boolean`) - Vmps (Boolean)
      - **loopdetect** (`boolean`) - Loopdetect (Boolean)
  - **evpn** (`object`) - Evpn (Object)

Elements:
- instances
- ethernet_segments
- replication_type
- mac_duplication_limit
- mac_duplication_ti...
    - **instances** (`array`) - Instances (List - Object)

Elements:
- number
- vlan_based
      - **number** (`object`) - Number (Integer, String)
      - **vlan_based** (`object`) - Vlan Based (Object)

Elements:
- replication_type
- encapsulation
- auto_route_target
- rd
- route_target_imports
- rout...
        - **replication_type** (`object`) - Replication Type (String, String)
        - **encapsulation** (`object`) - Encapsulation (String, String)
        - **auto_route_target** (`boolean`) - Auto Route Target (Boolean)
        - **rd** (`string`) - Rd (String)
        - **route_target_imports** (`array`) - Route Target Imports (List - String)
        - **route_target_exports** (`array`) - Route Target Exports (List - String)
        - **ip_local_learning_disable** (`boolean`) - IP Local Learning Disable (Boolean)
        - **ip_local_learning_enable** (`boolean`) - IP Local Learning Enable (Boolean)
        - **default_gateway_advertise** (`boolean`) - Default Gateway Advertise (Boolean)
        - **re_originate_route_type5** (`boolean`) - Re Originate Route Type5 (Boolean)
        - **multicast_advertise** (`object`) - Multicast Advertise (String, String)
    - **ethernet_segments** (`array`) - Ethernet Segments (List - Object)

Elements:
- es_value (required)
- df_election_wait_time
- redundancy
- identifier
      - **es_value** (`object`) **(required)** - Es Value (Integer, String)
      - **df_election_wait_time** (`object`) - Df Election Wait Time (Integer, String)
      - **redundancy** (`object`) - Redundancy (String, String)
      - **identifier** (`object`) - Identifier (String, String, String, String, String)
    - **replication_type** (`object`) - Replication Type (String, String)
    - **mac_duplication_limit** (`object`) - MAC Duplication Limit (Integer, String)
    - **mac_duplication_time** (`object`) - MAC Duplication Time (Integer, String)
    - **ip_duplication_limit** (`object`) - IP Duplication Limit (Integer, String)
    - **ip_duplication_time** (`object`) - IP Duplication Time (Integer, String)
    - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
    - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
    - **default_gateway_advertise** (`boolean`) - Default Gateway Advertise (Boolean)
    - **logging_peer_state** (`boolean`) - Logging Peer State (Boolean)
    - **route_target_auto_vni** (`boolean`) - Route Target Auto Vni (Boolean)
    - **anycast_gateway_mac_auto** (`boolean`) - Anycast Gateway MAC Auto (Boolean)
    - **multicast_advertise** (`boolean`) - Multicast Advertise (Boolean)
    - **flooding_suppression_address_resolution_disable** (`boolean`) - Flooding Suppression Address Resolution Disable (Boolean)
  - **flow** (`object`) - Flow (Object)

Elements:
- exporters
- monitors
- records
    - **exporters** (`array`) - Exporters (List - Object)

Elements:
- name (required)
- description
- destination_ip
- export_protocol
- option_applica...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **destination_ip** (`object`) - Destination IP (String, String)
      - **export_protocol** (`object`) - Export Protocol (String, String)
      - **option_application_attributes_timeout** (`object`) - Option Application Attributes Timeout (Integer, String)
      - **option_application_table_timeout** (`object`) - Option Application Table Timeout (Integer, String)
      - **option_interface_table_timeout** (`object`) - Option Interface Table Timeout (Integer, String)
      - **option_sampler_table** (`boolean`) - Option Sampler Table (Boolean)
      - **option_vrf_table_timeout** (`object`) - Option VRF Table Timeout (Integer, String)
      - **source_loopback** (`object`) - Source Loopback (Integer, String)
      - **source_gigabit_ethernet** (`object`) - Source Gigabit Ethernet (String, String)
      - **source_two_gigabit_ethernet** (`object`) - Source Two Gigabit Ethernet (String, String)
      - **source_five_gigabit_ethernet** (`object`) - Source Five Gigabit Ethernet (String, String)
      - **source_ten_gigabit_ethernet** (`object`) - Source Ten Gigabit Ethernet (String, String)
      - **source_twenty_five_gigabit_ethernet** (`object`) - Source Twenty Five Gigabit Ethernet (String, String)
      - **source_forty_gigabit_ethernet** (`object`) - Source Forty Gigabit Ethernet (String, String)
      - **source_hundred_gigabit_ethernet** (`object`) - Source Hundred Gigabit Ethernet (String, String)
      - **source_vlan** (`object`) - Source Vlan (Integer, String)
      - **source_port_channel** (`object`) - Source Port Channel (Integer, String)
      - **transport_udp** (`object`) - Transport Udp (Integer, String)
      - **template_data_timeout** (`object`) - Template Data Timeout (Integer, String)
      - **ttl** (`object`) - TTL (Integer, String)
    - **monitors** (`array`) - Monitors (List - Object)

Elements:
- name (required)
- description
- exporters
- cache_timeout_active
- cache_timeout_i...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **exporters** (`object`) - Exporters (Array, String)
      - **cache_timeout_active** (`object`) - Cache Timeout Active (Integer, String)
      - **cache_timeout_inactive** (`object`) - Cache Timeout Inactive (Integer, String)
      - **record** (`string`) - Record (String)
    - **records** (`array`) - Records (List - Object)

Elements:
- name (required)
- description
- match
- collect
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **match** (`object`) - Match (Object)

Elements:
- application_name
- connection_client_ipv4_address
- connection_client_ipv6_address
- connect...
        - **application_name** (`boolean`) - Application Name (Boolean)
        - **connection_client_ipv4_address** (`boolean`) - Connection Client Ipv4 Address (Boolean)
        - **connection_client_ipv6_address** (`boolean`) - Connection Client IPv6 Address (Boolean)
        - **connection_server_ipv4_address** (`boolean`) - Connection Server Ipv4 Address (Boolean)
        - **connection_server_ipv6_address** (`boolean`) - Connection Server IPv6 Address (Boolean)
        - **connection_server_transport_port** (`boolean`) - Connection Server Transport Port (Boolean)
        - **datalink_mac_source_address_input** (`boolean`) - Datalink MAC Source Address Input (Boolean)
        - **datalink_mac_destination_address_input** (`boolean`) - Datalink MAC Destination Address Input (Boolean)
        - **datalink_vlan** (`object`) - Datalink Vlan (String, String)
        - **datalink_source_vlan_id** (`boolean`) - Datalink Source Vlan ID (Boolean)
        - **datalink_destination_vlan_id** (`boolean`) - Datalink Destination Vlan ID (Boolean)
        - **flow_direction** (`boolean`) - Flow Direction (Boolean)
        - **flow_observation_point** (`boolean`) - Flow Observation Point (Boolean)
        - **interface_input** (`boolean`) - Interface Input (Boolean)
        - **ipv4_destination_address** (`boolean`) - Ipv4 Destination Address (Boolean)
        - **ipv4_protocol** (`boolean`) - Ipv4 Protocol (Boolean)
        - **ipv4_source_address** (`boolean`) - Ipv4 Source Address (Boolean)
        - **ipv4_tos** (`boolean`) - Ipv4 Tos (Boolean)
        - **ipv4_ttl** (`boolean`) - Ipv4 TTL (Boolean)
        - **ipv4_version** (`boolean`) - Ipv4 Version (Boolean)
        - **ipv6_destination_address** (`boolean`) - IPv6 Destination Address (Boolean)
        - **ipv6_protocol** (`boolean`) - IPv6 Protocol (Boolean)
        - **ipv6_source_address** (`boolean`) - IPv6 Source Address (Boolean)
        - **ipv6_version** (`boolean`) - IPv6 Version (Boolean)
        - **transport_destination_port** (`boolean`) - Transport Destination Port (Boolean)
        - **transport_source_port** (`boolean`) - Transport Source Port (Boolean)
        - **routing_vrf_input** (`boolean`) - Routing VRF Input (Boolean)
        - **vxlan_vnid** (`boolean`) - Vxlan Vnid (Boolean)
        - **vxlan_vtep_input** (`boolean`) - Vxlan Vtep Input (Boolean)
        - **vxlan_vtep_output** (`boolean`) - Vxlan Vtep Output (Boolean)
      - **collect** (`object`) - Collect (Object)

Elements:
- connection_initiator
- connection_new_connections
- connection_server_counter_bytes_networ...
        - **connection_initiator** (`boolean`) - Connection Initiator (Boolean)
        - **connection_new_connections** (`boolean`) - Connection New Connections (Boolean)
        - **connection_server_counter_bytes_network_long** (`boolean`) - Connection Server Counter Bytes Network Long (Boolean)
        - **connection_server_counter_packets_long** (`boolean`) - Connection Server Counter Packets Long (Boolean)
        - **counter_bytes_long** (`boolean`) - Counter Bytes Long (Boolean)
        - **counter_packets_long** (`boolean`) - Counter Packets Long (Boolean)
        - **datalink_mac_source_address_input** (`boolean`) - Datalink MAC Source Address Input (Boolean)
        - **flow_direction** (`boolean`) - Flow Direction (Boolean)
        - **interface_output** (`boolean`) - Interface Output (Boolean)
        - **timestamp_absolute_first** (`boolean`) - Timestamp Absolute First (Boolean)
        - **timestamp_absolute_last** (`boolean`) - Timestamp Absolute Last (Boolean)
        - **transport_tcp_flags** (`boolean`) - Transport Tcp Flags (Boolean)
  - **interfaces** (`object`) - Interfaces (Object)

Elements:
- ethernets
- loopbacks
- vlans
- nves
- port_channels
- tunnels
- bdis
- ranges
    - **ethernets** (`array`) - Ethernets (List - Object)

Elements:
- type (required)
- id (required)
- managed
- interface_groups
- interface_group_po...
      - **type** (`object`) **(required)** - Type (String, String)
      - **id** (`string`) **(required)** - ID (String)
      - **managed** (`boolean`) - Managed (Boolean)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **media_type** (`object`) - Media Type (String, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **mtu** (`object`) - MTU (Integer, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **vrf_forwarding** (`string`) - VRF Forwarding (String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- arp_inspection_trust
- arp_inspection_limit_rate
- dhcp_...
        - **address** (`object`) - Address (String, String)
        - **address_mask** (`object`) - Address Mask (String, String)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
        - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
        - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
        - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
        - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
        - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **global** (`boolean`) - Global (Boolean)
          - **vrf** (`string`) - VRF (String)
        - **access_group_in** (`string`) - Access Group In (String)
        - **access_group_out** (`string`) - Access Group Out (String)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **unreachables** (`boolean`) - Unreachables (Boolean)
        - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
        - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
        - **nat_inside** (`boolean`) - Nat Inside (Boolean)
        - **nat_outside** (`boolean`) - Nat Outside (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **verify_unicast_source_allow_self_ping** (`boolean`) - Verify Unicast Source Allow Self Ping (Boolean)
        - **verify_unicast_source_allow_default** (`boolean`) - Verify Unicast Source Allow Default (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
          - **prefix** (`object`) **(required)** - Prefix (String, String)
          - **eui_64** (`boolean`) - Eui 64 (Boolean)
        - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
        - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
          - **pim** (`boolean`) - Pim (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
        - **template** (`string`) - Template (String)
        - **enable** (`boolean`) - Enable (Boolean)
        - **local_address** (`object`) - Local Address (String, String)
        - **interval** (`object`) - Interval (Integer, String)
        - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
        - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
        - **echo** (`boolean`) - Echo (Boolean)
      - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- portfast
- portfast_disable
- bpduguard
- bpduguard_disable
- guard
- link_type
- po...
        - **portfast** (`boolean`) - Portfast (Boolean)
        - **portfast_disable** (`boolean`) - Portfast Disable (Boolean)
        - **bpduguard** (`boolean`) - Bpduguard (Boolean)
        - **bpduguard_disable** (`boolean`) - Bpduguard Disable (Boolean)
        - **guard** (`object`) - Guard (String, String)
        - **link_type** (`object`) - Link Type (String, String)
        - **portfast_trunk** (`boolean`) - Portfast Trunk (Boolean)
        - **portfast_edge** (`boolean`) - Portfast Edge (Boolean)
      - **speed** (`object`) - Speed (String, String)
      - **speed_nonegotiate** (`boolean`) - Speed Nonegotiate (Boolean)
      - **port_channel_id** (`object`) - Port Channel ID (Integer, String)
      - **port_channel_mode** (`object`) - Port Channel Mode (String, String)
      - **source_templates** (`array`) - Source Templates (List - Object)

Elements:
- name (required)
- merge
        - **name** (`string`) **(required)** - Name (String)
        - **merge** (`boolean`) - Merge (Boolean)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **negotiation_auto** (`boolean`) - Negotiation Auto (Boolean)
      - **service_policy_input** (`string`) - Service Policy Input (String)
      - **service_policy_output** (`string`) - Service Policy Output (String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
      - **logging_event_link_status** (`boolean`) - Logging Event Link Status (Boolean)
      - **device_tracking** (`boolean`) - Device Tracking (Boolean)
      - **device_tracking_attached_policies** (`array`) - Device Tracking Attached Policies (List - String)
      - **encapsulation_dot1q_vlan_id** (`object`) - Encapsulation Dot1Q Vlan ID (Integer, String)
      - **nbar_protocol_discovery** (`boolean`) - Nbar Protocol Discovery (Boolean)
      - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
        - **ip** (`boolean`) - IP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
      - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
        - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **authentication_null** (`boolean`) - Authentication Null (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **md5_auth_key** (`string`) - MD5 Auth Key (String)
          - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
          - **id** (`object`) - ID (Integer, String)
          - **areas** (`object`) - Areas (Array, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
        - **bfd** (`boolean`) - BFD (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
      - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
        - **area_tag** (`object`) - Area Tag (String, String)
        - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
          - **level** (`object`) **(required)** - Level (String, String)
          - **value** (`object`) **(required)** - Value (Integer, String)
        - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
      - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
        - **passive** (`boolean`) - Passive (Boolean)
        - **dense_mode** (`boolean`) - Dense Mode (Boolean)
        - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
        - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **border** (`boolean`) - Border (Boolean)
        - **bsr_border** (`boolean`) - Bsr Border (Boolean)
        - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **igmp** (`object`) - IGMP (Object)

Elements:
- version
        - **version** (`object`) - Version (Integer, String)
      - **switchport** (`object`) - Switchport (Object)

Elements:
- enable
- mode
- nonegotiate
- access_vlan
- voice_vlan
- trunk_allowed_vlans
- trunk_al...
        - **enable** (`boolean`) - Enable (Boolean)
        - **mode** (`object`) - Mode (String, String)
        - **nonegotiate** (`boolean`) - Nonegotiate (Boolean)
        - **access_vlan** (`object`) - Access Vlan (Integer, String)
        - **voice_vlan** (`object`) - Voice Vlan (Integer, String, String)
        - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

Elements:
- all
- none
- vlans
- add
- except
- remove
          - **all** (`boolean`) - All (Boolean)
          - **none** (`boolean`) - None (Boolean)
          - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **add** (`object`) - Add (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **except** (`object`) - Except (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **remove** (`object`) - Remove (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **trunk_allowed_vlans_legacy** (`object`) - Trunk Allowed Vlans Legacy (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
        - **trunk_native_vlan_tag** (`boolean`) - Trunk Native Vlan Tag (Boolean)
        - **trunk_native_vlan_id** (`object`) - Trunk Native Vlan ID (Integer, String)
        - **host** (`boolean`) - Host (Boolean)
      - **network_access_control** (`object`) - Network Access Control (Object)

Elements:
- authentication_periodic
- authentication_timer_reauthenticate
- authenticat...
        - **authentication_periodic** (`boolean`) - Authentication Periodic (Boolean)
        - **authentication_timer_reauthenticate** (`object`) - Authentication Timer Reauthenticate (Integer, String)
        - **authentication_timer_reauthenticate_server** (`boolean`) - Authentication Timer Reauthenticate Server (Boolean)
        - **mab** (`boolean`) - Mab (Boolean)
        - **mab_eap** (`boolean`) - Mab EAP (Boolean)
        - **dot1x_pae** (`object`) - Dot1X Pae (String, String)
        - **dot1x_timeout_auth_period** (`object`) - Dot1X Timeout Auth Period (Integer, String)
        - **dot1x_timeout_held_period** (`object`) - Dot1X Timeout Held Period (Integer, String)
        - **dot1x_timeout_quiet_period** (`object`) - Dot1X Timeout Quiet Period (Integer, String)
        - **dot1x_timeout_ratelimit_period** (`object`) - Dot1X Timeout Ratelimit Period (Integer, String)
        - **dot1x_timeout_server_timeout** (`object`) - Dot1X Timeout Server Timeout (Integer, String)
        - **dot1x_timeout_start_period** (`object`) - Dot1X Timeout Start Period (Integer, String)
        - **dot1x_timeout_supp_timeout** (`object`) - Dot1X Timeout Supp Timeout (Integer, String)
        - **dot1x_timeout_tx_period** (`object`) - Dot1X Timeout TX Period (Integer, String)
        - **dot1x_max_req** (`object`) - Dot1X Max Req (Integer, String)
        - **dot1x_max_reauth_req** (`object`) - Dot1X Max Reauth Req (Integer, String)
      - **auto_qos** (`object`) - Auto QoS (Object)

Elements:
- classify
- classify_police
- trust
- trust_cos
- trust_dscp
- video_cts
- video_ip_camera...
        - **classify** (`boolean`) - Classify (Boolean)
        - **classify_police** (`boolean`) - Classify Police (Boolean)
        - **trust** (`boolean`) - Trust (Boolean)
        - **trust_cos** (`boolean`) - Trust CoS (Boolean)
        - **trust_dscp** (`boolean`) - Trust DSCP (Boolean)
        - **video_cts** (`boolean`) - Video Cts (Boolean)
        - **video_ip_camera** (`boolean`) - Video IP Camera (Boolean)
        - **video_media_player** (`boolean`) - Video Media Player (Boolean)
        - **voip_cisco_phone** (`boolean`) - Voip Cisco Phone (Boolean)
        - **voip_cisco_softphone** (`boolean`) - Voip Cisco Softphone (Boolean)
        - **voip_trust** (`boolean`) - Voip Trust (Boolean)
        - **trust_device** (`object`) - Trust Device (String, String)
      - **cdp** (`boolean`) - CDP (Boolean)
      - **cdp_tlv_app** (`boolean`) - CDP Tlv App (Boolean)
      - **cdp_tlv_location** (`boolean`) - CDP Tlv Location (Boolean)
      - **cdp_tlv_server_location** (`boolean`) - CDP Tlv Server Location (Boolean)
      - **evpn_ethernet_segments** (`array`) - Evpn Ethernet Segments (List - Object)

Elements:
- es_value (required)
        - **es_value** (`object`) **(required)** - Es Value (Integer, String)
      - **carrier_delay_msec** (`object`) - Carrier Delay Msec (Integer, String)
      - **hold_queue_in** (`object`) - Hold Queue In (Integer, String)
      - **hold_queue_out** (`object`) - Hold Queue Out (Integer, String)
      - **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
        - **group_id** (`object`) **(required)** - Group ID (Integer, String)
        - **ip_primary_address** (`object`) - IP Primary Address (String, String)
        - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **preempt** (`boolean`) - Preempt (Boolean)
        - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
        - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
        - **authentication_text** (`string`) - Authentication Text (String)
        - **description** (`string`) - Description (String)
        - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
          - **object_id** (`object`) **(required)** - Object ID (Integer, String)
          - **decrement** (`object`) - Decrement (Integer, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **zone_member_security** (`string`) - Zone Member Security (String)
      - **service_instances** (`array`) - Service Instances (List - Object)

Elements:
- id (required)
- type
- encapsulation
        - **id** (`object`) **(required)** - ID (Integer, String)
        - **type** (`object`) - Type (String, String)
        - **encapsulation** (`object`) - Encapsulation (String, String)
    - **loopbacks** (`array`) - Loopbacks (List - Object)

Elements:
- id (required)
- interface_groups
- interface_group_policy
- description
- shutdow...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **ip_mtu** (`object`) - IP MTU (Integer, String)
      - **vrf_forwarding** (`string`) - VRF Forwarding (String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- access_group_in
- access_group_out
- redirects
- unreach...
        - **address** (`object`) - Address (String, String)
        - **address_mask** (`object`) - Address Mask (String, String)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **access_group_in** (`string`) - Access Group In (String)
        - **access_group_out** (`string`) - Access Group Out (String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **unreachables** (`boolean`) - Unreachables (Boolean)
        - **nat_inside** (`boolean`) - Nat Inside (Boolean)
        - **nat_outside** (`boolean`) - Nat Outside (Boolean)
        - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
        - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
          - **prefix** (`object`) **(required)** - Prefix (String, String)
          - **eui_64** (`boolean`) - Eui 64 (Boolean)
        - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
        - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
          - **pim** (`boolean`) - Pim (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
        - **ip** (`boolean`) - IP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
      - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
        - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **authentication_null** (`boolean`) - Authentication Null (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **md5_auth_key** (`string`) - MD5 Auth Key (String)
          - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
          - **id** (`object`) - ID (Integer, String)
          - **areas** (`object`) - Areas (Array, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
        - **bfd** (`boolean`) - BFD (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
      - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
        - **area_tag** (`object`) - Area Tag (String, String)
        - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
          - **level** (`object`) **(required)** - Level (String, String)
          - **value** (`object`) **(required)** - Value (Integer, String)
        - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
      - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
        - **passive** (`boolean`) - Passive (Boolean)
        - **dense_mode** (`boolean`) - Dense Mode (Boolean)
        - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
        - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **border** (`boolean`) - Border (Boolean)
        - **bsr_border** (`boolean`) - Bsr Border (Boolean)
        - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **igmp** (`object`) - IGMP (Object)

Elements:
- version
        - **version** (`object`) - Version (Integer, String)
      - **zone_member_security** (`string`) - Zone Member Security (String)
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- interface_groups
- interface_group_policy
- description
- shutdown
- ...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **ip_mtu** (`object`) - IP MTU (Integer, String)
      - **autostate** (`boolean`) - Autostate (Boolean)
      - **vrf_forwarding** (`string`) - VRF Forwarding (String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- local_proxy_arp
- arp_inspection_trust
- arp_inspection_...
        - **address** (`object`) - Address (String, String)
        - **address_mask** (`object`) - Address Mask (String, String)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **local_proxy_arp** (`boolean`) - Local Proxy ARP (Boolean)
        - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
        - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
        - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
        - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
        - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **global** (`boolean`) - Global (Boolean)
          - **vrf** (`string`) - VRF (String)
        - **access_group_in** (`string`) - Access Group In (String)
        - **access_group_out** (`string`) - Access Group Out (String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **unreachables** (`boolean`) - Unreachables (Boolean)
        - **nat_inside** (`boolean`) - Nat Inside (Boolean)
        - **nat_outside** (`boolean`) - Nat Outside (Boolean)
        - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
        - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
          - **prefix** (`object`) **(required)** - Prefix (String, String)
          - **eui_64** (`boolean`) - Eui 64 (Boolean)
        - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
        - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
          - **pim** (`boolean`) - Pim (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
        - **template** (`string`) - Template (String)
        - **enable** (`boolean`) - Enable (Boolean)
        - **local_address** (`object`) - Local Address (String, String)
        - **interval** (`object`) - Interval (Integer, String)
        - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
        - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
        - **echo** (`boolean`) - Echo (Boolean)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
        - **ip** (`boolean`) - IP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
      - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
        - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **authentication_null** (`boolean`) - Authentication Null (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **md5_auth_key** (`string`) - MD5 Auth Key (String)
          - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
          - **id** (`object`) - ID (Integer, String)
          - **areas** (`object`) - Areas (Array, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
        - **bfd** (`boolean`) - BFD (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
      - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
        - **area_tag** (`object`) - Area Tag (String, String)
        - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
          - **level** (`object`) **(required)** - Level (String, String)
          - **value** (`object`) **(required)** - Value (Integer, String)
        - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
      - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
        - **passive** (`boolean`) - Passive (Boolean)
        - **dense_mode** (`boolean`) - Dense Mode (Boolean)
        - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
        - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **border** (`boolean`) - Border (Boolean)
        - **bsr_border** (`boolean`) - Bsr Border (Boolean)
        - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **igmp** (`object`) - IGMP (Object)

Elements:
- version
        - **version** (`object`) - Version (Integer, String)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
        - **group_id** (`object`) **(required)** - Group ID (Integer, String)
        - **ip_primary_address** (`object`) - IP Primary Address (String, String)
        - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **preempt** (`boolean`) - Preempt (Boolean)
        - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
        - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
        - **authentication_text** (`string`) - Authentication Text (String)
        - **description** (`string`) - Description (String)
        - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
          - **object_id** (`object`) **(required)** - Object ID (Integer, String)
          - **decrement** (`object`) - Decrement (Integer, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **zone_member_security** (`string`) - Zone Member Security (String)
    - **nves** (`array`) - Nves (List - Object)

Elements:
- id (required)
- description
- shutdown
- host_reachability_protocol_bgp
- source_inter...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **host_reachability_protocol_bgp** (`boolean`) - Host Reachability Protocol BGP (Boolean)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **vni_vrfs** (`array`) - Vni VRFs (List - Object)

Elements:
- vni_from (required)
- vni_to
- vrf
        - **vni_from** (`object`) **(required)** - Vni From (Integer, String)
        - **vni_to** (`object`) - Vni To (Integer, String)
        - **vrf** (`string`) - VRF (String)
      - **vnis** (`array`) - Vnis (List - Object)

Elements:
- vni_from (required)
- vni_to
- ipv4_multicast_group
- ingress_replication
- local_rout...
        - **vni_from** (`object`) **(required)** - Vni From (Integer, String)
        - **vni_to** (`object`) - Vni To (Integer, String)
        - **ipv4_multicast_group** (`object`) - Ipv4 Multicast Group (String, String)
        - **ingress_replication** (`boolean`) - Ingress Replication (Boolean)
        - **local_routing** (`boolean`) - Local Routing (Boolean)
    - **port_channels** (`array`) - Port Channels (List - Object)

Elements:
- id (required)
- interface_groups
- interface_group_policy
- description
- shu...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **mtu** (`object`) - MTU (Integer, String)
      - **vrf_forwarding** (`string`) - VRF Forwarding (String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- arp_inspection_trust
- arp_inspection_limit_rate
- dhcp_...
        - **address** (`object`) - Address (String, String)
        - **address_mask** (`object`) - Address Mask (String, String)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
        - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
        - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
        - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
        - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
        - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **global** (`boolean`) - Global (Boolean)
          - **vrf** (`string`) - VRF (String)
        - **access_group_in** (`string`) - Access Group In (String)
        - **access_group_out** (`string`) - Access Group Out (String)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **unreachables** (`boolean`) - Unreachables (Boolean)
        - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
        - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
        - **nat_inside** (`boolean`) - Nat Inside (Boolean)
        - **nat_outside** (`boolean`) - Nat Outside (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
        - **verify_unicast_source_allow_self_ping** (`boolean`) - Verify Unicast Source Allow Self Ping (Boolean)
        - **verify_unicast_source_allow_default** (`boolean`) - Verify Unicast Source Allow Default (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
          - **prefix** (`object`) **(required)** - Prefix (String, String)
          - **eui_64** (`boolean`) - Eui 64 (Boolean)
        - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
        - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
          - **pim** (`boolean`) - Pim (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
        - **template** (`string`) - Template (String)
        - **enable** (`boolean`) - Enable (Boolean)
        - **local_address** (`object`) - Local Address (String, String)
        - **interval** (`object`) - Interval (Integer, String)
        - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
        - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
        - **echo** (`boolean`) - Echo (Boolean)
      - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- portfast
- portfast_disable
- bpduguard
- bpduguard_disable
- guard
- link_type
- po...
        - **portfast** (`boolean`) - Portfast (Boolean)
        - **portfast_disable** (`boolean`) - Portfast Disable (Boolean)
        - **bpduguard** (`boolean`) - Bpduguard (Boolean)
        - **bpduguard_disable** (`boolean`) - Bpduguard Disable (Boolean)
        - **guard** (`object`) - Guard (String, String)
        - **link_type** (`object`) - Link Type (String, String)
        - **portfast_trunk** (`boolean`) - Portfast Trunk (Boolean)
        - **portfast_edge** (`boolean`) - Portfast Edge (Boolean)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
      - **logging_event_link_status** (`boolean`) - Logging Event Link Status (Boolean)
      - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
        - **ip** (`boolean`) - IP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
      - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
        - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **authentication_null** (`boolean`) - Authentication Null (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **md5_auth_key** (`string`) - MD5 Auth Key (String)
          - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
          - **id** (`object`) - ID (Integer, String)
          - **areas** (`object`) - Areas (Array, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
        - **bfd** (`boolean`) - BFD (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
      - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
        - **area_tag** (`object`) - Area Tag (String, String)
        - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
          - **level** (`object`) **(required)** - Level (String, String)
          - **value** (`object`) **(required)** - Value (Integer, String)
        - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
      - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
        - **passive** (`boolean`) - Passive (Boolean)
        - **dense_mode** (`boolean`) - Dense Mode (Boolean)
        - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
        - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **border** (`boolean`) - Border (Boolean)
        - **bsr_border** (`boolean`) - Bsr Border (Boolean)
        - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **igmp** (`object`) - IGMP (Object)

Elements:
- version
        - **version** (`object`) - Version (Integer, String)
      - **switchport** (`object`) - Switchport (Object)

Elements:
- enable
- mode
- nonegotiate
- access_vlan
- voice_vlan
- trunk_allowed_vlans
- trunk_al...
        - **enable** (`boolean`) - Enable (Boolean)
        - **mode** (`object`) - Mode (String, String)
        - **nonegotiate** (`boolean`) - Nonegotiate (Boolean)
        - **access_vlan** (`object`) - Access Vlan (Integer, String)
        - **voice_vlan** (`object`) - Voice Vlan (Integer, String, String)
        - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

Elements:
- all
- none
- vlans
- add
- except
- remove
          - **all** (`boolean`) - All (Boolean)
          - **none** (`boolean`) - None (Boolean)
          - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **add** (`object`) - Add (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **except** (`object`) - Except (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **remove** (`object`) - Remove (Object)

Elements:
- ids
- ranges
            - **ids** (`object`) - Ids (Array, String)
            - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
        - **trunk_allowed_vlans_legacy** (`object`) - Trunk Allowed Vlans Legacy (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
        - **trunk_native_vlan_tag** (`boolean`) - Trunk Native Vlan Tag (Boolean)
        - **trunk_native_vlan_id** (`object`) - Trunk Native Vlan ID (Integer, String)
        - **host** (`boolean`) - Host (Boolean)
      - **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- description
- shutdown
- vrf_forwarding
- ip_mtu
- ipv4
- ipv...
        - **id** (`string`) **(required)** - ID (String)
        - **description** (`string`) - Description (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **vrf_forwarding** (`string`) - VRF Forwarding (String)
        - **ip_mtu** (`object`) - IP MTU (Integer, String)
        - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- arp_inspection_trust
- arp_inspection_limit_rate
- dhcp_...
          - **address** (`object`) - Address (String, String)
          - **address_mask** (`object`) - Address Mask (String, String)
          - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
          - **arp_inspection_trust** (`boolean`) - ARP Inspection Trust (Boolean)
          - **arp_inspection_limit_rate** (`object`) - ARP Inspection Limit Rate (Integer, String)
          - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
          - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
          - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
          - **dhcp_relay_information_option_vpn_id** (`boolean`) - DHCP Relay Information Option VPN ID (Boolean)
          - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
            - **address** (`object`) **(required)** - Address (String, String)
            - **global** (`boolean`) - Global (Boolean)
            - **vrf** (`string`) - VRF (String)
          - **access_group_in** (`string`) - Access Group In (String)
          - **access_group_out** (`string`) - Access Group Out (String)
          - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
            - **name** (`string`) **(required)** - Name (String)
            - **direction** (`object`) **(required)** - Direction (String, String)
          - **redirects** (`boolean`) - Redirects (Boolean)
          - **unreachables** (`boolean`) - Unreachables (Boolean)
          - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
          - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
          - **nat_inside** (`boolean`) - Nat Inside (Boolean)
          - **nat_outside** (`boolean`) - Nat Outside (Boolean)
          - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
          - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
          - **verify_unicast_source_allow_self_ping** (`boolean`) - Verify Unicast Source Allow Self Ping (Boolean)
          - **verify_unicast_source_allow_default** (`boolean`) - Verify Unicast Source Allow Default (Boolean)
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
          - **enable** (`boolean`) - Enable (Boolean)
          - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
            - **prefix** (`object`) **(required)** - Prefix (String, String)
            - **eui_64** (`boolean`) - Eui 64 (Boolean)
          - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
          - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
          - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
          - **mtu** (`object`) - MTU (Integer, String)
          - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
          - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
            - **name** (`string`) **(required)** - Name (String)
            - **direction** (`object`) **(required)** - Direction (String, String)
          - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
            - **pim** (`boolean`) - Pim (Boolean)
            - **bfd** (`boolean`) - BFD (Boolean)
            - **bsr_border** (`boolean`) - Bsr Border (Boolean)
            - **dr_priority** (`object`) - Dr Priority (Integer, String)
        - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
          - **template** (`string`) - Template (String)
          - **enable** (`boolean`) - Enable (Boolean)
          - **local_address** (`object`) - Local Address (String, String)
          - **interval** (`object`) - Interval (Integer, String)
          - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
          - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
          - **echo** (`boolean`) - Echo (Boolean)
        - **encapsulation_dot1q_vlan_id** (`object`) - Encapsulation Dot1Q Vlan ID (Integer, String)
        - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
        - **auto_qos** (`object`) - Auto QoS (Object)

Elements:
- classify
- classify_police
- trust
- trust_cos
- trust_dscp
- video_cts
- video_ip_camera...
          - **classify** (`boolean`) - Classify (Boolean)
          - **classify_police** (`boolean`) - Classify Police (Boolean)
          - **trust** (`boolean`) - Trust (Boolean)
          - **trust_cos** (`boolean`) - Trust CoS (Boolean)
          - **trust_dscp** (`boolean`) - Trust DSCP (Boolean)
          - **video_cts** (`boolean`) - Video Cts (Boolean)
          - **video_ip_camera** (`boolean`) - Video IP Camera (Boolean)
          - **video_media_player** (`boolean`) - Video Media Player (Boolean)
          - **voip_cisco_phone** (`boolean`) - Voip Cisco Phone (Boolean)
          - **voip_cisco_softphone** (`boolean`) - Voip Cisco Softphone (Boolean)
          - **voip_trust** (`boolean`) - Voip Trust (Boolean)
          - **trust_device** (`object`) - Trust Device (String, String)
        - **mpls** (`object`) - Mpls (Object)

Elements:
- ip
- mtu
          - **ip** (`boolean`) - IP (Boolean)
          - **mtu** (`object`) - MTU (Integer, String)
        - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
          - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
          - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
          - **authentication_null** (`boolean`) - Authentication Null (Boolean)
          - **cost** (`object`) - Cost (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
            - **id** (`object`) **(required)** - ID (Integer, String)
            - **md5_auth_key** (`string`) - MD5 Auth Key (String)
            - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
          - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
          - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
          - **network_type** (`object`) - Network Type (String, String)
          - **priority** (`object`) - Priority (Integer, String)
          - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
            - **id** (`object`) - ID (Integer, String)
            - **areas** (`object`) - Areas (Array, String)
          - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
        - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
          - **bfd** (`boolean`) - BFD (Boolean)
          - **cost** (`object`) - Cost (Integer, String)
          - **dead_interval** (`object`) - Dead Interval (Integer, String)
          - **hello_interval** (`object`) - Hello Interval (Integer, String)
          - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
          - **network_type** (`object`) - Network Type (String, String)
          - **priority** (`object`) - Priority (Integer, String)
        - **isis** (`object`) - ISIS (Object)

Elements:
- area_tag
- ipv4_metric_levels
- network_point_to_point
          - **area_tag** (`object`) - Area Tag (String, String)
          - **ipv4_metric_levels** (`array`) - Ipv4 Metric Levels (List - Object)

Elements:
- level (required)
- value (required)
            - **level** (`object`) **(required)** - Level (String, String)
            - **value** (`object`) **(required)** - Value (Integer, String)
          - **network_point_to_point** (`boolean`) - Network Point To Point (Boolean)
        - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
          - **passive** (`boolean`) - Passive (Boolean)
          - **dense_mode** (`boolean`) - Dense Mode (Boolean)
          - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
          - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **border** (`boolean`) - Border (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
        - **igmp** (`object`) - IGMP (Object)

Elements:
- version
          - **version** (`object`) - Version (Integer, String)
        - **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
          - **group_id** (`object`) **(required)** - Group ID (Integer, String)
          - **ip_primary_address** (`object`) - IP Primary Address (String, String)
          - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
          - **priority** (`object`) - Priority (Integer, String)
          - **preempt** (`boolean`) - Preempt (Boolean)
          - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
          - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
          - **authentication_text** (`string`) - Authentication Text (String)
          - **description** (`string`) - Description (String)
          - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
            - **object_id** (`object`) **(required)** - Object ID (Integer, String)
            - **decrement** (`object`) - Decrement (Integer, String)
          - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **zone_member_security** (`string`) - Zone Member Security (String)
      - **auto_qos** (`object`) - Auto QoS (Object)

Elements:
- classify
- classify_police
- trust
- trust_cos
- trust_dscp
- video_cts
- video_ip_camera...
        - **classify** (`boolean`) - Classify (Boolean)
        - **classify_police** (`boolean`) - Classify Police (Boolean)
        - **trust** (`boolean`) - Trust (Boolean)
        - **trust_cos** (`boolean`) - Trust CoS (Boolean)
        - **trust_dscp** (`boolean`) - Trust DSCP (Boolean)
        - **video_cts** (`boolean`) - Video Cts (Boolean)
        - **video_ip_camera** (`boolean`) - Video IP Camera (Boolean)
        - **video_media_player** (`boolean`) - Video Media Player (Boolean)
        - **voip_cisco_phone** (`boolean`) - Voip Cisco Phone (Boolean)
        - **voip_cisco_softphone** (`boolean`) - Voip Cisco Softphone (Boolean)
        - **voip_trust** (`boolean`) - Voip Trust (Boolean)
        - **trust_device** (`object`) - Trust Device (String, String)
      - **negotiation_auto** (`boolean`) - Negotiation Auto (Boolean)
      - **evpn_ethernet_segments** (`array`) - Evpn Ethernet Segments (List - Object)

Elements:
- es_value (required)
        - **es_value** (`object`) **(required)** - Es Value (Integer, String)
      - **evpn_ethernet_segments_legacy** (`array`) - Evpn Ethernet Segments Legacy (List - Object)

Elements:
- es_value (required)
        - **es_value** (`object`) **(required)** - Es Value (Integer, String)
      - **vrrp_v2** (`array`) - Vrrp V2 (List - Object)

Elements:
- group_id (required)
- ip_primary_address
- ip_secondary_addresses
- priority
- pree...
        - **group_id** (`object`) **(required)** - Group ID (Integer, String)
        - **ip_primary_address** (`object`) - IP Primary Address (String, String)
        - **ip_secondary_addresses** (`object`) - IP Secondary Addresses (Array, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **preempt** (`boolean`) - Preempt (Boolean)
        - **preempt_delay_minimum** (`object`) - Preempt Delay Minimum (Integer, String)
        - **timers_advertise_interval** (`object`) - Timers Advertise Interval (Integer, String)
        - **authentication_text** (`string`) - Authentication Text (String)
        - **description** (`string`) - Description (String)
        - **tracks** (`array`) - Tracks (List - Object)

Elements:
- object_id (required)
- decrement
          - **object_id** (`object`) **(required)** - Object ID (Integer, String)
          - **decrement** (`object`) - Decrement (Integer, String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **zone_member_security** (`string`) - Zone Member Security (String)
    - **tunnels** (`array`) - Tunnels (List - Object)

Elements:
- name (required)
- interface_groups
- interface_group_policy
- description
- shutdow...
      - **name** (`object`) **(required)** - Name (Integer, String)
      - **interface_groups** (`object`) - Interface Groups (Array, String)
      - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **description** (`string`) - Description (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **vrf_forwarding** (`string`) - VRF Forwarding (String)
      - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- address
- address_mask
- proxy_arp
- dhcp_relay_source_interface_type
- dhcp_relay_source_int...
        - **address** (`object`) - Address (String, String)
        - **address_mask** (`object`) - Address Mask (String, String)
        - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
        - **dhcp_relay_source_interface_type** (`object`) - DHCP Relay Source Interface Type (String, String)
        - **dhcp_relay_source_interface_id** (`object`) - DHCP Relay Source Interface ID (String, Integer)
        - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- global
- vrf
          - **address** (`object`) **(required)** - Address (String, String)
          - **global** (`boolean`) - Global (Boolean)
          - **vrf** (`string`) - VRF (String)
        - **access_group_in** (`string`) - Access Group In (String)
        - **access_group_out** (`string`) - Access Group Out (String)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **redirects** (`boolean`) - Redirects (Boolean)
        - **unreachables** (`boolean`) - Unreachables (Boolean)
        - **unnumbered_interface_type** (`object`) - Unnumbered Interface Type (String, String)
        - **unnumbered_interface_id** (`object`) - Unnumbered Interface ID (String, Integer)
        - **nat_inside** (`boolean`) - Nat Inside (Boolean)
        - **nat_outside** (`boolean`) - Nat Outside (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enable
- addresses
- link_local_addresses
- address_autoconfig_default
- address_dhcp
- mtu
-...
        - **enable** (`boolean`) - Enable (Boolean)
        - **addresses** (`array`) - Addresses (List - Object)

Elements:
- prefix (required)
- eui_64
          - **prefix** (`object`) **(required)** - Prefix (String, String)
          - **eui_64** (`boolean`) - Eui 64 (Boolean)
        - **link_local_addresses** (`array`) - Link Local Addresses (List - String)
        - **address_autoconfig_default** (`boolean`) - Address Autoconfig Default (Boolean)
        - **address_dhcp** (`boolean`) - Address DHCP (Boolean)
        - **mtu** (`object`) - MTU (Integer, String)
        - **nd_ra_suppress_all** (`boolean`) - ND RA Suppress All (Boolean)
        - **flow_monitors** (`array`) - Flow Monitors (List - Object)

Elements:
- name (required)
- direction (required)
          - **name** (`string`) **(required)** - Name (String)
          - **direction** (`object`) **(required)** - Direction (String, String)
        - **pim** (`object`) - Pim (Object)

Elements:
- pim
- bfd
- bsr_border
- dr_priority
          - **pim** (`boolean`) - Pim (Boolean)
          - **bfd** (`boolean`) - BFD (Boolean)
          - **bsr_border** (`boolean`) - Bsr Border (Boolean)
          - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **bfd** (`object`) - BFD (Object)

Elements:
- template
- enable
- local_address
- interval
- interval_min_rx
- interval_multiplier
- echo
        - **template** (`string`) - Template (String)
        - **enable** (`boolean`) - Enable (Boolean)
        - **local_address** (`object`) - Local Address (String, String)
        - **interval** (`object`) - Interval (Integer, String)
        - **interval_min_rx** (`object`) - Interval Min RX (Integer, String)
        - **interval_multiplier** (`object`) - Interval Multiplier (Integer, String)
        - **echo** (`boolean`) - Echo (Boolean)
      - **tunnel_destination_ipv4** (`object`) - Tunnel Destination Ipv4 (String, String)
      - **ospf** (`object`) - OSPF (Object)

Elements:
- authentication_key_chain
- authentication_message_digest
- authentication_null
- cost
- dead_...
        - **authentication_key_chain** (`string`) - Authentication Key Chain (String)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **authentication_null** (`boolean`) - Authentication Null (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **message_digest_keys** (`array`) - Message Digest Keys (List - Object)

Elements:
- id (required)
- md5_auth_key
- md5_auth_type
          - **id** (`object`) **(required)** - ID (Integer, String)
          - **md5_auth_key** (`string`) - MD5 Auth Key (String)
          - **md5_auth_type** (`object`) - MD5 Auth Type (String, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **multi_area_ids** (`object`) - Multi Area Ids (Array, String)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **process_ids** (`array`) - Process Ids (List - Object)

Elements:
- id
- areas
          - **id** (`object`) - ID (Integer, String)
          - **areas** (`object`) - Areas (Array, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
      - **ospfv3** (`object`) - Ospfv3 (Object)

Elements:
- bfd
- cost
- dead_interval
- hello_interval
- mtu_ignore
- network_type
- priority
        - **bfd** (`boolean`) - BFD (Boolean)
        - **cost** (`object`) - Cost (Integer, String)
        - **dead_interval** (`object`) - Dead Interval (Integer, String)
        - **hello_interval** (`object`) - Hello Interval (Integer, String)
        - **mtu_ignore** (`boolean`) - MTU Ignore (Boolean)
        - **network_type** (`object`) - Network Type (String, String)
        - **priority** (`object`) - Priority (Integer, String)
      - **pim** (`object`) - Pim (Object)

Elements:
- passive
- dense_mode
- sparse_mode
- sparse_dense_mode
- bfd
- border
- bsr_border
- dr_priori...
        - **passive** (`boolean`) - Passive (Boolean)
        - **dense_mode** (`boolean`) - Dense Mode (Boolean)
        - **sparse_mode** (`boolean`) - Sparse Mode (Boolean)
        - **sparse_dense_mode** (`boolean`) - Sparse Dense Mode (Boolean)
        - **bfd** (`boolean`) - BFD (Boolean)
        - **border** (`boolean`) - Border (Boolean)
        - **bsr_border** (`boolean`) - Bsr Border (Boolean)
        - **dr_priority** (`object`) - Dr Priority (Integer, String)
      - **igmp** (`object`) - IGMP (Object)

Elements:
- version
        - **version** (`object`) - Version (Integer, String)
      - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
      - **bandwidth** (`object`) - Bandwidth (Integer, String)
      - **ip_mtu** (`object`) - IP MTU (Integer, String)
      - **load_interval** (`object`) - Load Interval (Integer, String)
      - **snmp_trap_link_status** (`boolean`) - SNMP Trap Link Status (Boolean)
      - **logging_event_link_status_enable** (`boolean`) - Logging Event Link Status Enable (Boolean)
      - **tunnel_vrf** (`string`) - Tunnel VRF (String)
      - **tunnel_mode_ipsec_ipv4** (`boolean`) - Tunnel Mode Ipsec Ipv4 (Boolean)
      - **tunnel_mode_gre_multipoint** (`boolean`) - Tunnel Mode Gre Multipoint (Boolean)
      - **tunnel_protection_ipsec_profile** (`string`) - Tunnel Protection Ipsec Profile (String)
      - **tunnel_source** (`string`) - Tunnel Source (String)
      - **tunnel_key** (`object`) - Tunnel Key (Integer, String)
      - **tunnel_bandwidth_transmit** (`object`) - Tunnel Bandwidth Transmit (Integer, String)
      - **tunnel_bandwidth_receive** (`object`) - Tunnel Bandwidth Receive (Integer, String)
      - **ip_nhrp_authentication** (`string`) - IP Nhrp Authentication (String)
      - **ip_nhrp_network_id** (`object`) - IP Nhrp Network ID (Integer, String)
      - **ip_nhrp_nhs** (`array`) - IP Nhrp Nhs (List - Object)

Elements:
- ipv4 (required)
        - **ipv4** (`object`) **(required)** - Ipv4 (String, String)
      - **ip_nhrp_maps** (`array`) - IP Nhrp Maps (List - Object)

Elements:
- dest_ipv4 (required)
- nbma_ipv4 (required)
        - **dest_ipv4** (`object`) **(required)** - Dest Ipv4 (String, String)
        - **nbma_ipv4** (`object`) **(required)** - Nbma Ipv4 (String, String)
      - **ip_nhrp_redirect** (`boolean`) - IP Nhrp Redirect (Boolean)
      - **ip_nhrp_shortcut** (`boolean`) - IP Nhrp Shortcut (Boolean)
      - **mpls_nhrp** (`boolean`) - Mpls Nhrp (Boolean)
      - **service_policy_input** (`string`) - Service Policy Input (String)
      - **service_policy_output** (`string`) - Service Policy Output (String)
      - **zone_member_security** (`string`) - Zone Member Security (String)
    - **bdis** (`array`) - Bdis (List - Object)

Elements:
- id (required)
- mac_address
- ip_mtu
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **mac_address** (`object`) - MAC Address (String, String, String)
      - **ip_mtu** (`object`) - IP MTU (Integer, String)
    - **ranges** (`object`) - Ranges (Object)

Elements:
- ethernets
- port_channels
      - **ethernets** (`array`) - Ethernets (List - Object)

Elements:
- type (required)
- from (required)
- to (required)
- managed
- interface_groups
- ...
        - **type** (`object`) **(required)** - Type (String, String)
        - **from** (`string`) **(required)** - From (String)
        - **to** (`string`) **(required)** - To (String)
        - **managed** (`boolean`) - Managed (Boolean)
        - **interface_groups** (`object`) - Interface Groups (Array, String)
        - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
      - **port_channels** (`array`) - Port Channels (List - Object)

Elements:
- from (required)
- to (required)
- managed
- interface_groups
- interface_grou...
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
        - **managed** (`boolean`) - Managed (Boolean)
        - **interface_groups** (`object`) - Interface Groups (Array, String)
        - **interface_group_policy** (`object`) - Interface Group Policy (String, String)
  - **bridge_domains** (`array`) - Bridge Domains (List - Object)

Elements:
- id (required)
- member_vni
- member_interfaces
    - **id** (`object`) **(required)** - ID (Integer, String)
    - **member_vni** (`object`) - Member Vni (Integer, String)
    - **member_interfaces** (`array`) - Member Interfaces (List - Object)

Elements:
- name (required)
- service_instance
      - **name** (`object`) **(required)** - Name (String, String)
      - **service_instance** (`object`) - Service Instance (Integer, String)
  - **key_chains** (`array`) - Key Chains (List - Object)

Elements:
- name (required)
- macsec
- tcp
- keys
    - **name** (`string`) **(required)** - Name (String)
    - **macsec** (`boolean`) - Macsec (Boolean)
    - **tcp** (`boolean`) - Tcp (Boolean)
    - **keys** (`array`) - Keys (List - Object)

Elements:
- id (required)
- cryptographic_algorithm
- cryptographic_algorithm_tcp
- cryptographic_...
      - **id** (`object`) **(required)** - ID (String, Integer, String)
      - **cryptographic_algorithm** (`object`) - Cryptographic Algorithm (String, String)
      - **cryptographic_algorithm_tcp** (`object`) - Cryptographic Algorithm Tcp (String, String)
      - **cryptographic_algorithm_macsec** (`object`) - Cryptographic Algorithm Macsec (String, String)
      - **key_string_encryption** (`object`) - Key String Encryption (String, String)
      - **key_string_key** (`string`) - Key String Key (String)
      - **accept_lifetime_local** (`boolean`) - Accept Lifetime Local (Boolean)
      - **accept_lifetime_start_time** (`string`) - Accept Lifetime Start Time (String)
      - **accept_lifetime_start_month** (`object`) - Accept Lifetime Start Month (String, String)
      - **accept_lifetime_start_day** (`object`) - Accept Lifetime Start Day (Integer, String)
      - **accept_lifetime_start_year** (`object`) - Accept Lifetime Start Year (Integer, String)
      - **accept_lifetime_duration** (`object`) - Accept Lifetime Duration (Integer, String)
      - **accept_lifetime_infinite** (`boolean`) - Accept Lifetime Infinite (Boolean)
      - **accept_lifetime_end_time** (`string`) - Accept Lifetime End Time (String)
      - **accept_lifetime_end_month** (`object`) - Accept Lifetime End Month (String, String)
      - **accept_lifetime_end_day** (`object`) - Accept Lifetime End Day (Integer, String)
      - **accept_lifetime_end_year** (`object`) - Accept Lifetime End Year (Integer, String)
      - **send_lifetime_local** (`boolean`) - Send Lifetime Local (Boolean)
      - **send_lifetime_start_time** (`string`) - Send Lifetime Start Time (String)
      - **send_lifetime_start_month** (`object`) - Send Lifetime Start Month (String, String)
      - **send_lifetime_start_day** (`object`) - Send Lifetime Start Day (Integer, String)
      - **send_lifetime_start_year** (`object`) - Send Lifetime Start Year (Integer, String)
      - **send_lifetime_duration** (`object`) - Send Lifetime Duration (Integer, String)
      - **send_lifetime_infinite** (`boolean`) - Send Lifetime Infinite (Boolean)
      - **send_lifetime_end_time** (`string`) - Send Lifetime End Time (String)
      - **send_lifetime_end_month** (`object`) - Send Lifetime End Month (String, String)
      - **send_lifetime_end_day** (`object`) - Send Lifetime End Day (Integer, String)
      - **send_lifetime_end_year** (`object`) - Send Lifetime End Year (Integer, String)
      - **macsec_lifetime_local** (`boolean`) - Macsec Lifetime Local (Boolean)
      - **macsec_lifetime_start_time** (`string`) - Macsec Lifetime Start Time (String)
      - **macsec_lifetime_start_month** (`object`) - Macsec Lifetime Start Month (String, String)
      - **macsec_lifetime_start_day** (`object`) - Macsec Lifetime Start Day (Integer, String)
      - **macsec_lifetime_start_year** (`object`) - Macsec Lifetime Start Year (Integer, String)
      - **macsec_lifetime_duration** (`object`) - Macsec Lifetime Duration (Integer, String)
      - **macsec_lifetime_infinite** (`boolean`) - Macsec Lifetime Infinite (Boolean)
      - **macsec_lifetime_end_time** (`string`) - Macsec Lifetime End Time (String)
      - **macsec_lifetime_end_month** (`object`) - Macsec Lifetime End Month (String, String)
      - **macsec_lifetime_end_day** (`object`) - Macsec Lifetime End Day (Integer, String)
      - **macsec_lifetime_end_year** (`object`) - Macsec Lifetime End Year (Integer, String)
      - **send_id** (`object`) - Send ID (Integer, String)
      - **recv_id** (`object`) - Recv ID (Integer, String)
      - **include_tcp_options** (`boolean`) - Include Tcp Options (Boolean)
      - **accept_ao_mismatch** (`boolean`) - Accept Ao Mismatch (Boolean)
  - **l2_vfi** (`object`) - L2 Vfi (Object)

Elements:
- name (required)
- mode
- vpn_id
- neighbors
    - **name** (`string`) **(required)** - Name (String)
    - **mode** (`object`) - Mode (String, String)
    - **vpn_id** (`object`) - VPN ID (Integer, String)
    - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip_address (required)
- encapsulation
      - **ip_address** (`object`) **(required)** - IP Address (String, String)
      - **encapsulation** (`object`) - Encapsulation (String, String)
  - **license** (`object`) - License (Object)

Elements:
- boot_level
- boot_level_network_advantage_addon
- boot_level_network_essentials_addon
- sm...
    - **boot_level** (`object`) - Boot Level (String, String)
    - **boot_level_network_advantage_addon** (`object`) - Boot Level Network Advantage Addon (String, String)
    - **boot_level_network_essentials_addon** (`object`) - Boot Level Network Essentials Addon (String, String)
    - **smart_transport_type** (`object`) - Smart Transport Type (String, String)
    - **smart_url_cslu** (`string`) - Smart Url Cslu (String)
    - **accept_eula** (`boolean`) - Accept Eula (Boolean)
    - **udi_pid** (`string`) - Udi Pid (String)
    - **udi_sn** (`string`) - Udi Sn (String)
  - **line** (`object`) - Line (Object)

Elements:
- consoles
- vtys
- auxes
    - **consoles** (`array`) - Consoles (List - Object)

Elements:
- number (required)
- exec_timeout_minutes
- exec_timeout_seconds
- login_local
- lo...
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **login_local** (`boolean`) - Login Local (Boolean)
      - **login_authentication** (`string`) - Login Authentication (String)
      - **privilege_level** (`object`) - Privilege Level (Integer, String)
      - **stopbits** (`object`) - Stopbits (String, String)
      - **password_level** (`object`) - Password Level (Integer, String)
      - **password_type** (`object`) - Password Type (String, String)
      - **password** (`string`) - Password (String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **monitor** (`boolean`) - Monitor (Boolean)
      - **escape_character** (`string`) - Escape Character (String)
      - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
      - **transport_output** (`object`) - Transport Output (Array, String)
    - **vtys** (`array`) - Vtys (List - Object)

Elements:
- number_from (required)
- number_to
- access_classes
- exec_timeout_minutes
- exec_time...
      - **number_from** (`object`) **(required)** - Number From (Integer, String)
      - **number_to** (`object`) - Number To (Integer, String)
      - **access_classes** (`array`) - Access Classes (List - Object)

Elements:
- direction (required)
- access_list
- vrf_also
        - **direction** (`object`) **(required)** - Direction (String, String)
        - **access_list** (`string`) - Access List (String)
        - **vrf_also** (`boolean`) - VRF Also (Boolean)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **password_level** (`object`) - Password Level (Integer, String)
      - **password_type** (`object`) - Password Type (String, String)
      - **password** (`string`) - Password (String)
      - **login_authentication** (`string`) - Login Authentication (String)
      - **transport_preferred_protocol** (`object`) - Transport Preferred Protocol (String, String)
      - **authorization_exec** (`string`) - Authorization Exec (String)
      - **authorization_exec_default** (`boolean`) - Authorization Exec Default (Boolean)
      - **transport_input_all** (`boolean`) - Transport Input All (Boolean)
      - **transport_input_none** (`boolean`) - Transport Input None (Boolean)
      - **transport_input** (`object`) - Transport Input (Array, String)
      - **session_timeout** (`object`) - Session Timeout (Integer, String)
      - **monitor** (`boolean`) - Monitor (Boolean)
      - **escape_character** (`string`) - Escape Character (String)
      - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
      - **transport_output** (`object`) - Transport Output (Array, String)
    - **auxes** (`array`) - Auxes (List - Object)

Elements:
- number (required)
- exec_timeout_minutes
- exec_timeout_seconds
- monitor
- stopbits
...
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **exec_timeout_minutes** (`object`) - Exec Timeout Minutes (Integer, String)
      - **exec_timeout_seconds** (`object`) - Exec Timeout Seconds (Integer, String)
      - **monitor** (`boolean`) - Monitor (Boolean)
      - **stopbits** (`object`) - Stopbits (String, String)
      - **password_level** (`object`) - Password Level (Integer, String)
      - **password_type** (`object`) - Password Type (String, String)
      - **password** (`string`) - Password (String)
      - **escape_character** (`string`) - Escape Character (String)
      - **logging_synchronous** (`boolean`) - Logging Synchronous (Boolean)
      - **transport_output** (`object`) - Transport Output (Array, String)
  - **evpn_profile** (`object`) - Evpn Profile (Object)

Elements:
- profiles
    - **profiles** (`array`) - Profiles (List - Object)

Elements:
- name (required)
- evi_base
- l2vni_base
      - **name** (`string`) **(required)** - Name (String)
      - **evi_base** (`object`) - Evi Base (Integer, String)
      - **l2vni_base** (`object`) - L2Vni Base (Integer, String)
  - **lldp** (`object`) - LLDP (Object)

Elements:
- run
- holdtime
- timer
- ipv4_management_addresses
- ipv6_management_addresses
- management_v...
    - **run** (`boolean`) - Run (Boolean)
    - **holdtime** (`object`) - Holdtime (Integer, String)
    - **timer** (`object`) - Timer (Integer, String)
    - **ipv4_management_addresses** (`object`) - Ipv4 Management Addresses (Array, String)
    - **ipv6_management_addresses** (`object`) - IPv6 Management Addresses (Array, String)
    - **management_vlan** (`object`) - Management Vlan (Integer, String)
    - **system_names** (`array`) - System Names (List - Object)

Elements:
- switch_id (required)
- name
      - **switch_id** (`object`) **(required)** - Switch ID (Integer, String)
      - **name** (`string`) - Name (String)
  - **logging** (`object`) - Logging (Object)

Elements:
- monitor_severity
- buffered_size
- buffered_severity
- buffered_size_legacy
- buffered_sev...
    - **monitor_severity** (`string`) - Monitor Severity (String)
    - **buffered_size** (`object`) - Buffered Size (Integer, String)
    - **buffered_severity** (`string`) - Buffered Severity (String)
    - **buffered_size_legacy** (`object`) - Buffered Size Legacy (Integer, String)
    - **buffered_severity_legacy** (`string`) - Buffered Severity Legacy (String)
    - **console** (`boolean`) - Console (Boolean)
    - **console_severity** (`string`) - Console Severity (String)
    - **facility** (`object`) - Facility (String, String)
    - **history_size** (`object`) - History Size (Integer, String)
    - **history_severity** (`string`) - History Severity (String)
    - **trap** (`boolean`) - Trap (Boolean)
    - **trap_severity** (`string`) - Trap Severity (String)
    - **origin_id_type** (`object`) - Origin ID Type (String, String)
    - **origin_id_name** (`string`) - Origin ID Name (String)
    - **file_name** (`string`) - File Name (String)
    - **file_max_size** (`object`) - File Max Size (Integer, String)
    - **file_min_size** (`object`) - File Min Size (Integer, String)
    - **file_severity** (`string`) - File Severity (String)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **count** (`boolean`) - Count (Boolean)
    - **persistent_url** (`string`) - Persistent Url (String)
    - **persistent_size** (`object`) - Persistent Size (Integer, String)
    - **persistent_filesize** (`object`) - Persistent Filesize (Integer, String)
    - **rate_limit_all** (`object`) - Rate Limit All (Integer, String)
    - **source_interfaces_vrf** (`array`) - Source Interfaces VRF (List - Object)

Elements:
- vrf (required)
- interface_type
- interface_id
      - **vrf** (`string`) **(required)** - VRF (String)
      - **interface_type** (`object`) - Interface Type (String, String)
      - **interface_id** (`object`) - Interface ID (String, Integer)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- ip (required)
- vrf
- transport_udp_ports
- transport_tcp_ports
- transport_tls_ports
      - **ip** (`object`) **(required)** - IP (String, String)
      - **vrf** (`string`) - VRF (String)
      - **transport_udp_ports** (`array`) - Transport Udp Ports (List - Integer)
      - **transport_tcp_ports** (`array`) - Transport Tcp Ports (List - Integer)
      - **transport_tls_ports** (`array`) - Transport TLS Ports (List - Object)

Elements:
- port (required)
- profile
        - **port** (`object`) **(required)** - Port (Integer, String)
        - **profile** (`string`) - Profile (String)
  - **mdt_subscriptions** (`array`) - Mdt Subscriptions (List - Object)

Elements:
- id
- stream
- encoding
- source_vrf
- source_ip
- update_policy_periodic
...
    - **id** (`object`) - ID (Integer, String)
    - **stream** (`string`) - Stream (String)
    - **encoding** (`string`) - Encoding (String)
    - **source_vrf** (`string`) - Source VRF (String)
    - **source_ip** (`object`) - Source IP (String, String)
    - **update_policy_periodic** (`object`) - Update Policy Periodic (Integer, String)
    - **update_policy_on_change** (`boolean`) - Update Policy On Change (Boolean)
    - **filter_xpath** (`string`) - Filter Xpath (String)
    - **receivers** (`array`) - Receivers (List - Object)

Elements:
- ip (required)
- port (required)
- protocol (required)
      - **ip** (`object`) **(required)** - IP (String, String)
      - **port** (`object`) **(required)** - Port (Integer, String)
      - **protocol** (`string`) **(required)** - Protocol (String)
  - **msdp** (`object`) - Msdp (Object)

Elements:
- originator_id_interface_type
- originator_id_interface_id
- passwords
- peers
- vrfs
    - **originator_id_interface_type** (`object`) - Originator ID Interface Type (String, String)
    - **originator_id_interface_id** (`object`) - Originator ID Interface ID (String, Integer)
    - **passwords** (`array`) - Passwords (List - Object)

Elements:
- host (required)
- encryption
- password (required)
      - **host** (`object`) **(required)** - Host (String, String)
      - **encryption** (`object`) - Encryption (Integer, String)
      - **password** (`string`) **(required)** - Password (String)
    - **peers** (`array`) - Peers (List - Object)

Elements:
- host (required)
- remote_as
- connect_source_interface_type
- connect_source_interfac...
      - **host** (`object`) **(required)** - Host (String, String)
      - **remote_as** (`object`) - Remote AS (Integer, String)
      - **connect_source_interface_type** (`object`) - Connect Source Interface Type (String, String)
      - **connect_source_interface_id** (`object`) - Connect Source Interface ID (String, Integer)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- originator_id_interface_type
- originator_id_interface_id
- passwords...
      - **vrf** (`string`) **(required)** - VRF (String)
      - **originator_id_interface_type** (`object`) - Originator ID Interface Type (String, String)
      - **originator_id_interface_id** (`object`) - Originator ID Interface ID (String, Integer)
      - **passwords** (`array`) - Passwords (List - Object)

Elements:
- host (required)
- encryption
- password (required)
        - **host** (`object`) **(required)** - Host (String, String)
        - **encryption** (`object`) - Encryption (Integer, String)
        - **password** (`string`) **(required)** - Password (String)
      - **peers** (`array`) - Peers (List - Object)

Elements:
- host (required)
- remote_as
- connect_source_interface_type
- connect_source_interfac...
        - **host** (`object`) **(required)** - Host (String, String)
        - **remote_as** (`object`) - Remote AS (Integer, String)
        - **connect_source_interface_type** (`object`) - Connect Source Interface Type (String, String)
        - **connect_source_interface_id** (`object`) - Connect Source Interface ID (String, Integer)
  - **mpls** (`object`) - Mpls (Object)

Elements:
- label_protocol
- label_mode_all_vrfs_all_afs_per_vrf
- label_mode_all_vrfs_all_afs_per_prefix...
    - **label_protocol** (`string`) - Label Protocol (String)
    - **label_mode_all_vrfs_all_afs_per_vrf** (`boolean`) - Label Mode All VRFs All Afs Per VRF (Boolean)
    - **label_mode_all_vrfs_all_afs_per_prefix** (`boolean`) - Label Mode All VRFs All Afs Per Prefix (Boolean)
    - **label_mode_all_vrfs_all_afs_per_ce** (`boolean`) - Label Mode All VRFs All Afs Per Ce (Boolean)
    - **label_mode_all_vrfs_all_afs_vrf_conn_aggr** (`boolean`) - Label Mode All VRFs All Afs VRF Conn Aggr (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv4_per_vrf** (`boolean`) - Label Mode All VRFs BGP Vpnv4 Per VRF (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv4_per_prefix** (`boolean`) - Label Mode All VRFs BGP Vpnv4 Per Prefix (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv4_per_ce** (`boolean`) - Label Mode All VRFs BGP Vpnv4 Per Ce (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv4_vrf_conn_aggr** (`boolean`) - Label Mode All VRFs BGP Vpnv4 VRF Conn Aggr (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv6_per_vrf** (`boolean`) - Label Mode All VRFs BGP Vpnv6 Per VRF (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv6_per_prefix** (`boolean`) - Label Mode All VRFs BGP Vpnv6 Per Prefix (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv6_per_ce** (`boolean`) - Label Mode All VRFs BGP Vpnv6 Per Ce (Boolean)
    - **label_mode_all_vrfs_bgp_vpnv6_vrf_conn_aggr** (`boolean`) - Label Mode All VRFs BGP Vpnv6 VRF Conn Aggr (Boolean)
  - **multicast** (`object`) - Multicast (Object)

Elements:
- multipath
- multipath_s_g_hash
- vrfs
    - **multipath** (`boolean`) - Multipath (Boolean)
    - **multipath_s_g_hash** (`object`) - Multipath S G Hash (String, String)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- multipath
- multipath_s_g_hash
      - **vrf** (`string`) **(required)** - VRF (String)
      - **multipath** (`boolean`) - Multipath (Boolean)
      - **multipath_s_g_hash** (`object`) - Multipath S G Hash (String, String)
  - **nat** (`object`) - Nat (Object)

Elements:
- inside_source_interfaces
    - **inside_source_interfaces** (`array`) - Inside Source Interfaces (List - Object)

Elements:
- id (required)
- interfaces
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- interface_type (required)
- interface_id
- overload
        - **interface_type** (`object`) **(required)** - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
        - **overload** (`boolean`) - Overload (Boolean)
  - **ntp** (`object`) - NTP (Object)

Elements:
- authenticate
- logging
- access_group_peer_acl
- access_group_query_only_acl
- access_group_se...
    - **authenticate** (`boolean`) - Authenticate (Boolean)
    - **logging** (`boolean`) - Logging (Boolean)
    - **access_group_peer_acl** (`string`) - Access Group Peer ACL (String)
    - **access_group_query_only_acl** (`string`) - Access Group Query Only ACL (String)
    - **access_group_serve_acl** (`string`) - Access Group Serve ACL (String)
    - **access_group_serve_only_acl** (`string`) - Access Group Serve Only ACL (String)
    - **authentication_keys** (`array`) - Authentication Keys (List - Object)

Elements:
- number (required)
- trusted
- mode
- key
- encryption_type
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **trusted** (`boolean`) - Trusted (Boolean)
      - **mode** (`object`) - Mode (String, String)
      - **key** (`string`) - Key (String)
      - **encryption_type** (`object`) - Encryption Type (Integer, String)
    - **clock_period** (`object`) - Clock Period (Integer, String)
    - **master** (`boolean`) - Master (Boolean)
    - **master_stratum** (`object`) - Master Stratum (Integer, String)
    - **passive** (`boolean`) - Passive (Boolean)
    - **update_calendar** (`boolean`) - Update Calendar (Boolean)
    - **source_interface_type** (`object`) - Source Interface Type (String, String)
    - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **servers** (`array`) - Servers (List - Object)

Elements:
- ip (required)
- vrf
- source_interface_type
- source_interface_id
- key
- prefer
- ...
      - **ip** (`object`) **(required)** - IP (String, String)
      - **vrf** (`string`) - VRF (String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **key** (`object`) - Key (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **version** (`object`) - Version (Integer, String)
      - **burst** (`boolean`) - Burst (Boolean)
      - **iburst** (`boolean`) - Iburst (Boolean)
      - **periodic** (`boolean`) - Periodic (Boolean)
    - **peers** (`array`) - Peers (List - Object)

Elements:
- ip (required)
- vrf
- source_interface_type
- source_interface_id
- key
- prefer
- ve...
      - **ip** (`object`) **(required)** - IP (String, String)
      - **vrf** (`string`) - VRF (String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **key** (`object`) - Key (Integer, String)
      - **prefer** (`boolean`) - Prefer (Boolean)
      - **version** (`object`) - Version (Integer, String)
  - **object_groups_fqdn** (`array`) - Object Groups FQDN (List - Object)

Elements:
- name (required)
- description
- group_objects
- patterns
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **group_objects** (`object`) - Group Objects (Array, String)
    - **patterns** (`object`) - Patterns (Array, String)
  - **object_groups_network** (`array`) - Object Groups Network (List - Object)

Elements:
- name (required)
- description
- hosts
- network_addresses
- address_r...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **hosts** (`object`) - Hosts (Array, String)
    - **network_addresses** (`array`) - Network Addresses (List - Object)

Elements:
- address (required)
- mask (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **mask** (`object`) **(required)** - Mask (String, String)
    - **address_ranges** (`array`) - Address Ranges (List - Object)

Elements:
- start (required)
- end (required)
      - **start** (`object`) **(required)** - Start (String, String)
      - **end** (`object`) **(required)** - End (String, String)
    - **group_objects** (`object`) - Group Objects (Array, String)
  - **object_groups_service** (`array`) - Object Groups Service (List - Object)

Elements:
- name (required)
- description
- group_objects
- protocol_numbers
- ah...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **group_objects** (`object`) - Group Objects (Array, String)
    - **protocol_numbers** (`object`) - Protocol Numbers (Array, String)
    - **ahp** (`boolean`) - Ahp (Boolean)
    - **eigrp** (`boolean`) - Eigrp (Boolean)
    - **esp** (`boolean`) - Esp (Boolean)
    - **gre** (`boolean`) - Gre (Boolean)
    - **icmp** (`boolean`) - Icmp (Boolean)
    - **igmp** (`boolean`) - IGMP (Boolean)
    - **ip** (`boolean`) - IP (Boolean)
    - **ipinip** (`boolean`) - Ipinip (Boolean)
    - **nos** (`boolean`) - Nos (Boolean)
    - **ospf** (`boolean`) - OSPF (Boolean)
    - **pcp** (`boolean`) - Pcp (Boolean)
    - **pim** (`boolean`) - Pim (Boolean)
    - **tcp_protocol** (`boolean`) - Tcp Protocol (Boolean)
    - **udp_protocol** (`boolean`) - Udp Protocol (Boolean)
    - **icmp_port_number** (`object`) - Icmp Port Number (Integer, String)
    - **icmp_alternate_address** (`boolean`) - Icmp Alternate Address (Boolean)
    - **icmp_conversion_error** (`boolean`) - Icmp Conversion Error (Boolean)
    - **icmp_echo** (`boolean`) - Icmp Echo (Boolean)
    - **icmp_echo_reply** (`boolean`) - Icmp Echo Reply (Boolean)
    - **icmp_information_reply** (`boolean`) - Icmp Information Reply (Boolean)
    - **icmp_information_request** (`boolean`) - Icmp Information Request (Boolean)
    - **icmp_mask_reply** (`boolean`) - Icmp Mask Reply (Boolean)
    - **icmp_mask_request** (`boolean`) - Icmp Mask Request (Boolean)
    - **icmp_mobile_redirect** (`boolean`) - Icmp Mobile Redirect (Boolean)
    - **icmp_parameter_problem** (`boolean`) - Icmp Parameter Problem (Boolean)
    - **icmp_redirect** (`boolean`) - Icmp Redirect (Boolean)
    - **icmp_router_advertisement** (`boolean`) - Icmp Router Advertisement (Boolean)
    - **icmp_router_solicitation** (`boolean`) - Icmp Router Solicitation (Boolean)
    - **icmp_source_quench** (`boolean`) - Icmp Source Quench (Boolean)
    - **icmp_time_exceeded** (`boolean`) - Icmp Time Exceeded (Boolean)
    - **icmp_timestamp_reply** (`boolean`) - Icmp Timestamp Reply (Boolean)
    - **icmp_timestamp_request** (`boolean`) - Icmp Timestamp Request (Boolean)
    - **icmp_traceroute** (`boolean`) - Icmp Traceroute (Boolean)
    - **icmp_unreachable** (`boolean`) - Icmp Unreachable (Boolean)
    - **tcp_dst_ports** (`array`) - Tcp Dst Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **tcp_dst_port_list** (`object`) - Tcp Dst Port List (Array, String)
    - **tcp_dst_port_ranges** (`array`) - Tcp Dst Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **tcp_src_ports** (`array`) - Tcp Src Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **tcp_src_port_list** (`object`) - Tcp Src Port List (Array, String)
    - **tcp_src_port_ranges** (`array`) - Tcp Src Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **tcp_src_dst_ports_op** (`array`) - Tcp Src Dst Ports Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_operator (required...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_dst_port_list** (`array`) - Tcp Src Dst Port List (List - Object)

Elements:
- src_port (required)
- dst_port (required)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_dst_ports_src_op** (`array`) - Tcp Src Dst Ports Src Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_port (required...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_dst_ports_dst_op** (`array`) - Tcp Src Dst Ports Dst Op (List - Object)

Elements:
- src_port (required)
- dst_operator (required)
- dst_port (required...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_range_dst_ports_op** (`array`) - Tcp Src Range Dst Ports Op (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- operator (re...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_range_dst_port_list** (`array`) - Tcp Src Range Dst Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- dst_port (r...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_src_dst_range_ports_op** (`array`) - Tcp Src Dst Range Ports Op (List - Object)

Elements:
- operator (required)
- src_port (required)
- dst_min_port (requir...
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **tcp_src_dst_range_port_list** (`array`) - Tcp Src Dst Range Port List (List - Object)

Elements:
- src_port (required)
- dst_min_port (required)
- dst_max_port (r...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **tcp_src_range_dst_range_port_list** (`array`) - Tcp Src Range Dst Range Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- dst_m...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **udp_dst_ports** (`array`) - Udp Dst Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **udp_dst_port_list** (`object`) - Udp Dst Port List (Array, String)
    - **udp_dst_port_ranges** (`array`) - Udp Dst Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **udp_src_ports** (`array`) - Udp Src Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **udp_src_port_list** (`object`) - Udp Src Port List (Array, String)
    - **udp_src_port_ranges** (`array`) - Udp Src Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **udp_src_dst_ports_op** (`array`) - Udp Src Dst Ports Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_operator (required...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_dst_port_list** (`array`) - Udp Src Dst Port List (List - Object)

Elements:
- src_port (required)
- dst_port (required)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_dst_ports_src_op** (`array`) - Udp Src Dst Ports Src Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_port (required...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_dst_ports_dst_op** (`array`) - Udp Src Dst Ports Dst Op (List - Object)

Elements:
- src_port (required)
- dst_operator (required)
- dst_port (required...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_range_dst_ports_op** (`array`) - Udp Src Range Dst Ports Op (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- operator (re...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_range_dst_port_list** (`array`) - Udp Src Range Dst Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- dst_port (r...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **udp_src_dst_range_ports_op** (`array`) - Udp Src Dst Range Ports Op (List - Object)

Elements:
- operator (required)
- src_port (required)
- dst_min_port (requir...
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **udp_src_dst_range_port_list** (`array`) - Udp Src Dst Range Port List (List - Object)

Elements:
- src_port (required)
- dst_min_port (required)
- dst_max_port (r...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **udp_src_range_dst_range_port_list** (`array`) - Udp Src Range Dst Range Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- dst_m...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **tcp_udp_dst_ports** (`array`) - Tcp Udp Dst Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **tcp_udp_dst_port_list** (`object`) - Tcp Udp Dst Port List (Array, String)
    - **tcp_udp_dst_port_ranges** (`array`) - Tcp Udp Dst Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **tcp_udp_src_ports** (`array`) - Tcp Udp Src Ports (List - Object)

Elements:
- operator (required)
- port (required)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **port** (`object`) **(required)** - Port (String, Integer, String)
    - **tcp_udp_src_port_list** (`object`) - Tcp Udp Src Port List (Array, String)
    - **tcp_udp_src_port_ranges** (`array`) - Tcp Udp Src Port Ranges (List - Object)

Elements:
- min_port (required)
- max_port (required)
      - **min_port** (`object`) **(required)** - Min Port (String, Integer, String)
      - **max_port** (`object`) **(required)** - Max Port (String, Integer, String)
    - **tcp_udp_src_dst_ports_op** (`array`) - Tcp Udp Src Dst Ports Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_operator (requ...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_dst_port_list** (`array`) - Tcp Udp Src Dst Port List (List - Object)

Elements:
- src_port (required)
- dst_port (required)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_dst_ports_src_op** (`array`) - Tcp Udp Src Dst Ports Src Op (List - Object)

Elements:
- src_operator (required)
- src_port (required)
- dst_port (requ...
      - **src_operator** (`object`) **(required)** - Src Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_dst_ports_dst_op** (`array`) - Tcp Udp Src Dst Ports Dst Op (List - Object)

Elements:
- src_port (required)
- dst_operator (required)
- dst_port (requ...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_operator** (`object`) **(required)** - Dst Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_range_dst_ports_op** (`array`) - Tcp Udp Src Range Dst Ports Op (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- operator...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_range_dst_port_list** (`array`) - Tcp Udp Src Range Dst Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- dst_por...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_port** (`object`) **(required)** - Dst Port (String, Integer, String)
    - **tcp_udp_src_dst_range_ports_op** (`array`) - Tcp Udp Src Dst Range Ports Op (List - Object)

Elements:
- operator (required)
- src_port (required)
- dst_min_port (re...
      - **operator** (`object`) **(required)** - Operator (String, String)
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **tcp_udp_src_dst_range_port_list** (`array`) - Tcp Udp Src Dst Range Port List (List - Object)

Elements:
- src_port (required)
- dst_min_port (required)
- dst_max_por...
      - **src_port** (`object`) **(required)** - Src Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
    - **tcp_udp_src_range_dst_range_port_list** (`array`) - Tcp Udp Src Range Dst Range Port List (List - Object)

Elements:
- src_min_port (required)
- src_max_port (required)
- d...
      - **src_min_port** (`object`) **(required)** - Src Min Port (String, Integer, String)
      - **src_max_port** (`object`) **(required)** - Src Max Port (String, Integer, String)
      - **dst_min_port** (`object`) **(required)** - Dst Min Port (String, Integer, String)
      - **dst_max_port** (`object`) **(required)** - Dst Max Port (String, Integer, String)
  - **pim** (`object`) - Pim (Object)

Elements:
- autorp
- autorp_listener
- bsr_candidate_interface_type
- bsr_candidate_interface_id
- bsr_can...
    - **autorp** (`boolean`) - Autorp (Boolean)
    - **autorp_listener** (`boolean`) - Autorp Listener (Boolean)
    - **bsr_candidate_interface_type** (`object`) - Bsr Candidate Interface Type (String, String)
    - **bsr_candidate_interface_id** (`object`) - Bsr Candidate Interface ID (String, Integer)
    - **bsr_candidate_mask** (`object`) - Bsr Candidate Mask (Integer, String)
    - **bsr_candidate_priority** (`object`) - Bsr Candidate Priority (Integer, String)
    - **bsr_candidate_accept_rp_candidate** (`string`) - Bsr Candidate Accept Rp Candidate (String)
    - **register_source_interface_type** (`object`) - Register Source Interface Type (String, String)
    - **register_source_interface_id** (`object`) - Register Source Interface ID (String, Integer)
    - **ssm_range** (`string`) - Ssm Range (String)
    - **ssm_default** (`boolean`) - Ssm Default (Boolean)
    - **rp_address** (`object`) - Rp Address (String, String)
    - **rp_address_override** (`boolean`) - Rp Address Override (Boolean)
    - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
    - **rp_addresses** (`array`) - Rp Addresses (List - Object)

Elements:
- access_list (required)
- rp_address
- override
- bidir
      - **access_list** (`string`) **(required)** - Access List (String)
      - **rp_address** (`object`) - Rp Address (String, String)
      - **override** (`boolean`) - Override (Boolean)
      - **bidir** (`boolean`) - Bidir (Boolean)
    - **rp_candidates** (`array`) - Rp Candidates (List - Object)

Elements:
- interface (required)
- group_list
- interval
- priority
- bidir
      - **interface** (`string`) **(required)** - Interface (String)
      - **group_list** (`string`) - Group List (String)
      - **interval** (`object`) - Interval (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **bidir** (`boolean`) - Bidir (Boolean)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- autorp
- autorp_listener
- bsr_candidate_interface_type
- bsr_candida...
      - **vrf** (`string`) **(required)** - VRF (String)
      - **autorp** (`boolean`) - Autorp (Boolean)
      - **autorp_listener** (`boolean`) - Autorp Listener (Boolean)
      - **bsr_candidate_interface_type** (`object`) - Bsr Candidate Interface Type (String, String)
      - **bsr_candidate_interface_id** (`object`) - Bsr Candidate Interface ID (String, Integer)
      - **bsr_candidate_mask** (`object`) - Bsr Candidate Mask (Integer, String)
      - **bsr_candidate_priority** (`object`) - Bsr Candidate Priority (Integer, String)
      - **bsr_candidate_accept_rp_candidate** (`string`) - Bsr Candidate Accept Rp Candidate (String)
      - **register_source_interface_type** (`object`) - Register Source Interface Type (String, String)
      - **register_source_interface_id** (`object`) - Register Source Interface ID (String, Integer)
      - **cache_rpf_oif** (`boolean`) - Cache Rpf Oif (Boolean)
      - **ssm_range** (`string`) - Ssm Range (String)
      - **ssm_default** (`boolean`) - Ssm Default (Boolean)
      - **rp_address** (`object`) - Rp Address (String, String)
      - **rp_address_override** (`boolean`) - Rp Address Override (Boolean)
      - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
      - **rp_addresses** (`array`) - Rp Addresses (List - Object)

Elements:
- access_list (required)
- rp_address
- override
- bidir
        - **access_list** (`string`) **(required)** - Access List (String)
        - **rp_address** (`object`) - Rp Address (String, String)
        - **override** (`boolean`) - Override (Boolean)
        - **bidir** (`boolean`) - Bidir (Boolean)
      - **rp_candidates** (`array`) - Rp Candidates (List - Object)

Elements:
- interface (required)
- group_list
- interval
- priority
- bidir
        - **interface** (`string`) **(required)** - Interface (String)
        - **group_list** (`string`) - Group List (String)
        - **interval** (`object`) - Interval (Integer, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **bidir** (`boolean`) - Bidir (Boolean)
  - **ipv6_dhcp_pools** (`array`) - IPv6 DHCP Pools (List - Object)

Elements:
- name (required)
- vrf
- address_prefixes
- prefix_delegation_pool_name
- pr...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^\s]*$`
    - **vrf** (`string`) - VRF (String)
    - **address_prefixes** (`array`) - Address Prefixes (List - Object)

Elements:
- address (required)
- valid_lifetime
- preferred_lifetime
      - **address** (`object`) **(required)** - Address (String, String)
      - **valid_lifetime** (`object`) - Valid Lifetime (Integer, String, String)
      - **preferred_lifetime** (`object`) - Preferred Lifetime (Integer, String, String)
    - **prefix_delegation_pool_name** (`string`) - Prefix Delegation Pool Name (String)
    - **prefix_delegation_pool_valid_lifetime** (`object`) - Prefix Delegation Pool Valid Lifetime (Integer, String, String)
    - **prefix_delegation_pool_preferred_lifetime** (`object`) - Prefix Delegation Pool Preferred Lifetime (Integer, String, String)
    - **prefix_delegation_prefixes** (`array`) - Prefix Delegation Prefixes (List - Object)

Elements:
- prefix (required)
- hex_string
- iaid
- valid_lifetime
- preferr...
      - **prefix** (`object`) **(required)** - Prefix (String, String)
      - **hex_string** (`object`) - Hex String (String, String)
      - **iaid** (`object`) - Iaid (String, String)
      - **valid_lifetime** (`object`) - Valid Lifetime (Integer, String, String)
      - **preferred_lifetime** (`object`) - Preferred Lifetime (Integer, String, String)
    - **dns_servers** (`object`) - DNS Servers (Array, String)
    - **domain_names** (`object`) - Domain Names (Array, String)
    - **bootfile_url** (`string`) - Bootfile Url (String)
    - **sntp_addresses** (`object`) - Sntp Addresses (Array, String)
    - **link_addresses** (`array`) - Link Addresses (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **option_include_all** (`boolean`) - Option Include All (Boolean)
    - **vendor_specifics** (`array`) - Vendor Specifics (List - Object)

Elements:
- enterprise_id (required)
- suboptions
      - **enterprise_id** (`object`) **(required)** - Enterprise ID (Integer, String)
      - **suboptions** (`array`) - Suboptions (List - Object)

Elements:
- number (required)
- address
- ascii
- hex
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **address** (`string`) - Address (String)
        - **ascii** (`string`) - ASCII (String)
        - **hex** (`object`) - Hex (String, String)
    - **import_dns_server** (`boolean`) - Import DNS Server (Boolean)
    - **import_domain_name** (`boolean`) - Import Domain Name (Boolean)
    - **information_refresh_days** (`object`) - Information Refresh Days (Integer, String)
    - **information_refresh_hours** (`object`) - Information Refresh Hours (Integer, String)
    - **information_refresh_minutes** (`object`) - Information Refresh Minutes (Integer, String)
    - **information_refresh_infinite** (`boolean`) - Information Refresh Infinite (Boolean)
  - **ipv6_local_pools** (`array`) - IPv6 Local Pools (List - Object)

Elements:
- name (required)
- start_address
- prefix_length
- group
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^\s]*$`
    - **start_address** (`object`) - Start Address (String, String)
    - **prefix_length** (`object`) - Prefix Length (Integer, String)
    - **group** (`string`) - Group (String)
  - **ipv6_pim** (`object`) - IPv6 Pim (Object)

Elements:
- rp_address
- rp_address_access_list
- rp_address_bidir
- vrfs
    - **rp_address** (`object`) - Rp Address (String, String)
    - **rp_address_access_list** (`string`) - Rp Address Access List (String)
    - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
    - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- rp_address
- rp_address_access_list
- rp_address_bidir
      - **vrf** (`string`) **(required)** - VRF (String)
        - Pattern: `^[a-zA-Z0-9_-]+$`
      - **rp_address** (`object`) - Rp Address (String, String)
      - **rp_address_access_list** (`string`) - Rp Address Access List (String)
      - **rp_address_bidir** (`boolean`) - Rp Address Bidir (Boolean)
  - **prefix_lists** (`array`) - Prefix Lists (List - Object)

Elements:
- name (required)
- description
- seqs
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^\s]*$`
    - **description** (`string`) - Description (String)
    - **seqs** (`array`) - Seqs (List - Object)

Elements:
- seq (required)
- action
- prefix
- greater_equal
- less_equal
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **prefix** (`object`) - Prefix (String, String)
      - **greater_equal** (`object`) - Greater Equal (Integer, String)
      - **less_equal** (`object`) - Less Equal (Integer, String)
  - **ipv6_prefix_lists** (`array`) - IPv6 Prefix Lists (List - Object)

Elements:
- name (required)
- description
- seqs
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^\s]*$`
    - **description** (`string`) - Description (String)
    - **seqs** (`array`) - Seqs (List - Object)

Elements:
- seq (required)
- action
- prefix
- greater_equal
- less_equal
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **action** (`object`) - Action (String, String)
      - **prefix** (`string`) - Prefix (String)
      - **greater_equal** (`object`) - Greater Equal (Integer, String)
      - **less_equal** (`object`) - Less Equal (Integer, String)
  - **qos** (`object`) - QoS (Object)

Elements:
- queue_softmax_multiplier
    - **queue_softmax_multiplier** (`object`) - Queue Softmax Multiplier (Integer, String)
  - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- name (required)
- entries
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[^\s]*$`
    - **entries** (`array`) - Entries (List - Object)

Elements:
- seq (required)
- operation
- description
- continue
- continue_sequence_number
- ma...
      - **seq** (`object`) **(required)** - Seq (Integer, String)
      - **operation** (`object`) - Operation (String, String)
      - **description** (`string`) - Description (String)
      - **continue** (`boolean`) - Continue (Boolean)
      - **continue_sequence_number** (`object`) - Continue Sequence Number (Integer, String)
      - **match** (`object`) - Match (Object)

Elements:
- interfaces
- ipv4_address_access_lists
- ipv4_address_prefix_lists
- ipv4_next_hop_access_li...
        - **interfaces** (`object`) - Interfaces (Array, String)
        - **ipv4_address_access_lists** (`object`) - Ipv4 Address Access Lists (Array, String)
        - **ipv4_address_prefix_lists** (`object`) - Ipv4 Address Prefix Lists (Array, String)
        - **ipv4_next_hop_access_lists** (`object`) - Ipv4 Next Hop Access Lists (Array, String)
        - **ipv4_next_hop_prefix_lists** (`object`) - Ipv4 Next Hop Prefix Lists (Array, String)
        - **ipv6_address_access_lists** (`string`) - IPv6 Address Access Lists (String)
        - **ipv6_address_prefix_lists** (`string`) - IPv6 Address Prefix Lists (String)
        - **ipv6_next_hop_access_lists** (`string`) - IPv6 Next Hop Access Lists (String)
        - **ipv6_next_hop_prefix_lists** (`string`) - IPv6 Next Hop Prefix Lists (String)
        - **route_type** (`object`) - Route Type (Object)

Elements:
- external
- external_type_1
- external_type_2
- internal
- level_1
- level_2
- local
          - **external** (`boolean`) - External (Boolean)
          - **external_type_1** (`boolean`) - External Type 1 (Boolean)
          - **external_type_2** (`boolean`) - External Type 2 (Boolean)
          - **internal** (`boolean`) - Internal (Boolean)
          - **level_1** (`boolean`) - Level 1 (Boolean)
          - **level_2** (`boolean`) - Level 2 (Boolean)
          - **local** (`boolean`) - Local (Boolean)
        - **source_protocol** (`object`) - Source Protocol (Object)

Elements:
- bgp
- connected
- eigrp
- isis
- lisp
- ospf
- ospfv3
- rip
- static
          - **bgp** (`object`) - BGP (Array, String)
          - **connected** (`boolean`) - Connected (Boolean)
          - **eigrp** (`object`) - Eigrp (Array, String)
          - **isis** (`boolean`) - ISIS (Boolean)
          - **lisp** (`boolean`) - Lisp (Boolean)
          - **ospf** (`object`) - OSPF (Array, String)
          - **ospfv3** (`object`) - Ospfv3 (Array, String)
          - **rip** (`boolean`) - Rip (Boolean)
          - **static** (`boolean`) - Static (Boolean)
        - **tags** (`object`) - Tags (Array, String)
        - **track** (`object`) - Track (Integer, String)
        - **as_paths** (`object`) - AS Paths (Array, String)
        - **community_lists** (`object`) - Community Lists (Array, String)
        - **community_list_exact_match** (`boolean`) - Community List Exact Match (Boolean)
        - **extcommunity_lists** (`object`) - Extcommunity Lists (Array, String)
        - **local_preferences** (`object`) - Local Preferences (Array, String)
      - **set** (`object`) - Set (Object)

Elements:
- default_interfaces
- global
- interfaces
- ipv4_address
- ipv4_default_global_next_hop_address...
        - **default_interfaces** (`object`) - Default Interfaces (Array, String)
        - **global** (`boolean`) - Global (Boolean)
        - **interfaces** (`object`) - Interfaces (Array, String)
        - **ipv4_address** (`string`) - Ipv4 Address (String)
        - **ipv4_default_global_next_hop_addresses** (`object`) - Ipv4 Default Global Next Hop Addresses (Array, String)
        - **ipv4_default_next_hop_addresses** (`object`) - Ipv4 Default Next Hop Addresses (Array, String)
        - **ipv4_global_next_hop_addresses** (`object`) - Ipv4 Global Next Hop Addresses (Array, String)
        - **ipv4_next_hop_addresses** (`object`) - Ipv4 Next Hop Addresses (Array, String)
        - **ipv4_next_hop_self** (`boolean`) - Ipv4 Next Hop Self (Boolean)
        - **ipv4_next_hop_unchanged** (`boolean`) - Ipv4 Next Hop Unchanged (Boolean)
        - **ipv4_qos_group** (`object`) - Ipv4 QoS Group (Integer, String)
        - **ipv6_addresses** (`object`) - IPv6 Addresses (Array, String)
        - **ipv6_default_global_next_hop** (`object`) - IPv6 Default Global Next Hop (String, String)
        - **ipv6_default_next_hop_addresses** (`object`) - IPv6 Default Next Hop Addresses (Array, String)
        - **ipv6_next_hop_addresses** (`object`) - IPv6 Next Hop Addresses (Array, String)
        - **level_1** (`boolean`) - Level 1 (Boolean)
        - **level_1_2** (`boolean`) - Level 1 2 (Boolean)
        - **level_2** (`boolean`) - Level 2 (Boolean)
        - **metric_change** (`string`) - Metric Change (String)
        - **metric_value** (`object`) - Metric Value (Integer, String)
        - **metric_delay** (`string`) - Metric Delay (String)
        - **metric_reliability** (`object`) - Metric Reliability (Integer, String)
        - **metric_loading** (`object`) - Metric Loading (Integer, String)
        - **metric_mtu** (`object`) - Metric MTU (Integer, String)
        - **metric_type** (`object`) - Metric Type (String, String)
        - **tag** (`object`) - Tag (Integer, String)
        - **vrf** (`string`) - VRF (String)
        - **as_path_prepend_as** (`string`) - AS Path Prepend AS (String)
        - **as_path_prepend_last_as** (`object`) - AS Path Prepend Last AS (Integer, String)
        - **as_path_tag** (`boolean`) - AS Path Tag (Boolean)
        - **as_path_replace_any** (`boolean`) - AS Path Replace Any (Boolean)
        - **as_path_replace_as** (`object`) - AS Path Replace AS (Array, String)
        - **community_none** (`boolean`) - Community None (Boolean)
        - **communities** (`object`) - Communities (Array, String)
        - **communities_additive** (`boolean`) - Communities Additive (Boolean)
        - **community_list_delete** (`boolean`) - Community List Delete (Boolean)
        - **community_list_standard** (`object`) - Community List Standard (Integer, String)
        - **community_list_expanded** (`object`) - Community List Expanded (Integer, String)
        - **community_list_name** (`string`) - Community List Name (String)
        - **extcomunity_rt** (`object`) - Extcomunity Rt (Array, String)
        - **extcomunity_soo** (`string`) - Extcomunity Soo (String)
        - **extcomunity_vpn_distinguisher** (`string`) - Extcomunity VPN Distinguisher (String)
        - **extcomunity_vpn_distinguisher_additive** (`boolean`) - Extcomunity VPN Distinguisher Additive (Boolean)
        - **local_preference** (`object`) - Local Preference (Integer, String)
        - **weight** (`object`) - Weight (Integer, String)
  - **routing** (`object`) - Routing (Object)

Elements:
- bgp
- eigrp_processes
- ospf_processes
- isis_processes
- static_routes
    - **bgp** (`object`) - BGP (Object)

Elements:
- as_number (required)
- router_id
- router_id_interface_type
- router_id_interface_id
- templat...
      - **as_number** (`object`) **(required)** - AS Number (Integer, String)
      - **router_id** (`object`) - Router ID (String, String)
      - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
      - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
      - **template_peer_policies** (`array`) - Template Peer Policies (List - Object)

Elements:
- name (required)
- send_community
- route_maps
- route_reflector_clie...
        - **name** (`object`) **(required)** - Name (String, String)
        - **send_community** (`object`) - Send Community (String, String)
        - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- route_map_name (required)
          - **direction** (`object`) **(required)** - Direction (String, String)
          - **route_map_name** (`object`) **(required)** - Route Map Name (String, String)
        - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
        - **allowas_in_as_number** (`object`) - Allowas In AS Number (Integer, String)
        - **as_override_split_horizon** (`boolean`) - AS Override Split Horizon (Boolean)
      - **default_ipv4_unicast** (`boolean`) - Default Ipv4 Unicast (Boolean)
      - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
      - **address_family** (`object`) - Address Family (Object)

Elements:
- ipv4_unicast
- ipv4_mvpn
- ipv6_unicast
- vpnv4_unicast
- vpnv6_unicast
- l2vpn_evp...
        - **ipv4_unicast** (`object`) - Ipv4 Unicast (Object)

Elements:
- aggregate_addresses
- networks
- neighbors
- vrfs
- redistribute
- admin_distances
- ...
          - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- mask (required)
            - **address** (`object`) **(required)** - Address (String, String)
            - **mask** (`object`) **(required)** - Mask (String, String)
          - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- mask
- route_map
- backdoor
            - **network** (`object`) **(required)** - Network (String, String)
            - **mask** (`object`) - Mask (String, String)
            - **route_map** (`string`) - Route Map (String)
            - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
            - **ip** (`object`) **(required)** - IP (String, String)
            - **activate** (`boolean`) - Activate (Boolean)
            - **send_community** (`object`) - Send Community (String, String)
            - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
            - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
            - **default_originate** (`boolean`) - Default Originate (Boolean)
            - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
            - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- name (required)
            - **inherit_peer_policy** (`string`) - Inherit Peer Policy (String)
              - Pattern: `^[a-zA-Z0-9_-]+$`
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- advertise_l2vpn_evpn
- router_id
- router_id_interface_type
- router_...
            - **vrf** (`string`) **(required)** - VRF (String)
            - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
            - **router_id** (`object`) - Router ID (String, String)
            - **router_id_interface_type** (`object`) - Router ID Interface Type (String, String)
            - **router_id_interface_id** (`object`) - Router ID Interface ID (String, Integer)
            - **aggregate_addresses** (`array`) - Aggregate Addresses (List - Object)

Elements:
- address (required)
- mask (required)
- summary_only
            - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- mask
- route_map
- backdoor
            - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- remote_as (required)
- description
- shutdown
- cluster_id
- log_...
            - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
            - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- distance (required)
- source_ip (required)
- wildcard (required)
- acl
            - **distance_bgp_external** (`object`) - Distance BGP External (Integer, String)
            - **distance_bgp_internal** (`object`) - Distance BGP Internal (Integer, String)
            - **distance_bgp_local** (`object`) - Distance BGP Local (Integer, String)
            - **maximum_paths_ebgp** (`object`) - Maximum Paths Ebgp (Integer, String)
            - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
            - **import_path_selection_all** (`boolean`) - Import Path Selection All (Boolean)
          - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
            - **connected** (`boolean`) - Connected (Boolean)
            - **connected_route_map** (`string`) - Connected Route Map (String)
            - **connected_metric** (`object`) - Connected Metric (Integer, String)
            - **static** (`boolean`) - Static (Boolean)
            - **static_route_map** (`string`) - Static Route Map (String)
            - **static_metric** (`object`) - Static Metric (Integer, String)
          - **admin_distances** (`array`) - Admin Distances (List - Object)

Elements:
- distance (required)
- source_ip (required)
- wildcard (required)
- acl
            - **distance** (`object`) **(required)** - Distance (Integer, String)
            - **source_ip** (`object`) **(required)** - Source IP (String, String)
            - **wildcard** (`object`) **(required)** - Wildcard (String, String)
            - **acl** (`string`) - ACL (String)
          - **distance_bgp_external** (`object`) - Distance BGP External (Integer, String)
          - **distance_bgp_internal** (`object`) - Distance BGP Internal (Integer, String)
          - **distance_bgp_local** (`object`) - Distance BGP Local (Integer, String)
          - **maximum_paths_ebgp** (`object`) - Maximum Paths Ebgp (Integer, String)
          - **maximum_paths_ibgp** (`object`) - Maximum Paths Ibgp (Integer, String)
        - **ipv4_mvpn** (`object`) - Ipv4 Mvpn (Object)

Elements:
- neighbors
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
            - **ip** (`object`) **(required)** - IP (String, String)
            - **activate** (`boolean`) - Activate (Boolean)
            - **send_community** (`object`) - Send Community (String, String)
        - **ipv6_unicast** (`object`) - IPv6 Unicast (Object)

Elements:
- networks
- vrfs
- neighbors
- redistribute
          - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- route_map
- backdoor
            - **network** (`object`) **(required)** - Network (String, String)
            - **route_map** (`string`) - Route Map (String)
            - **backdoor** (`boolean`) - Backdoor (Boolean)
          - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- advertise_l2vpn_evpn
- networks
- redistribute
            - **vrf** (`string`) **(required)** - VRF (String)
            - **advertise_l2vpn_evpn** (`boolean`) - Advertise L2Vpn Evpn (Boolean)
            - **networks** (`array`) - Networks (List - Object)

Elements:
- network (required)
- route_map
- backdoor
- evpn
            - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
            - **ip** (`object`) **(required)** - IP (String, String)
            - **activate** (`boolean`) - Activate (Boolean)
            - **send_community** (`object`) - Send Community (String, String)
            - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
            - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
            - **default_originate** (`boolean`) - Default Originate (Boolean)
            - **default_originate_route_map** (`string`) - Default Originate Route Map (String)
            - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- direction (required)
- name (required)
          - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_route_map
- connected_metric
- static
- static_route_map
- stat...
            - **connected** (`boolean`) - Connected (Boolean)
            - **connected_route_map** (`string`) - Connected Route Map (String)
            - **connected_metric** (`object`) - Connected Metric (Integer, String)
            - **static** (`boolean`) - Static (Boolean)
            - **static_route_map** (`string`) - Static Route Map (String)
            - **static_metric** (`object`) - Static Metric (Integer, String)
        - **vpnv4_unicast** (`object`) - Vpnv4 Unicast (Object)

Elements:
- enable
          - **enable** (`boolean`) - Enable (Boolean)
        - **vpnv6_unicast** (`object`) - Vpnv6 Unicast (Object)

Elements:
- enable
          - **enable** (`boolean`) - Enable (Boolean)
        - **l2vpn_evpn** (`object`) - L2Vpn Evpn (Object)

Elements:
- rewrite_evpn_rt_asn
- bgp_nexthop_trigger_delay
- neighbors
          - **rewrite_evpn_rt_asn** (`boolean`) - Rewrite Evpn Rt Asn (Boolean)
          - **bgp_nexthop_trigger_delay** (`object`) - BGP Nexthop Trigger Delay (Integer, String)
          - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- activate
- send_community
- route_reflector_client
- soft_reconfi...
            - **ip** (`object`) **(required)** - IP (String, String)
            - **activate** (`boolean`) - Activate (Boolean)
            - **send_community** (`object`) - Send Community (String, String)
            - **route_reflector_client** (`boolean`) - Route Reflector Client (Boolean)
            - **soft_reconfiguration** (`object`) - Soft Reconfiguration (String, String)
            - **route_maps** (`array`) - Route Maps (List - Object)

Elements:
- in_out (required)
- name (required)
            - **inherit_peer_policy** (`string`) - Inherit Peer Policy (String)
              - Pattern: `^[a-zA-Z0-9_-]+$`
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- remote_as
- description
- shutdown
- cluster_id
- disable_connect...
        - **ip** (`object`) **(required)** - IP (String, String)
        - **remote_as** (`object`) - Remote AS (Integer, String)
        - **description** (`string`) - Description (String)
        - **shutdown** (`boolean`) - Shutdown (Boolean)
        - **cluster_id** (`object`) - Cluster ID (String, String)
        - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
        - **fall_over_default_enable** (`boolean`) - Fall Over Default Enable (Boolean)
        - **fall_over_default_route_map** (`string`) - Fall Over Default Route Map (String)
        - **fall_over_bfd** (`boolean`) - Fall Over BFD (Boolean)
        - **fall_over_bfd_multi_hop** (`boolean`) - Fall Over BFD Multi Hop (Boolean)
        - **fall_over_bfd_single_hop** (`boolean`) - Fall Over BFD Single Hop (Boolean)
        - **fall_over_bfd_check_control_plane_failure** (`boolean`) - Fall Over BFD Check Control Plane Failure (Boolean)
        - **fall_over_bfd_strict_mode** (`boolean`) - Fall Over BFD Strict Mode (Boolean)
        - **fall_over_maximum_metric_route_map** (`string`) - Fall Over Maximum Metric Route Map (String)
        - **local_as** (`object`) - Local AS (Integer, String)
        - **local_as_no_prepend** (`boolean`) - Local AS No Prepend (Boolean)
        - **local_as_replace_as** (`boolean`) - Local AS Replace AS (Boolean)
        - **local_as_dual_as** (`boolean`) - Local AS Dual AS (Boolean)
        - **log_neighbor_changes** (`boolean`) - Log Neighbor Changes (Boolean)
        - **password_type** (`object`) - Password Type (Integer, String)
        - **password** (`string`) - Password (String)
        - **peer_group** (`string`) - Peer Group (String)
        - **timers_keepalive** (`object`) - Timers Keepalive (Integer, String)
        - **timers_holdtime** (`object`) - Timers Holdtime (Integer, String)
        - **timers_minimum_neighbor_holdtime** (`object`) - Timers Minimum Neighbor Holdtime (Integer, String)
        - **ttl_security_hops** (`object`) - TTL Security Hops (Integer, String)
        - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
        - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
        - **ebgp_multihop** (`boolean`) - Ebgp Multihop (Boolean)
        - **ebgp_multihop_max_hop** (`object`) - Ebgp Multihop Max Hop (Integer, String)
        - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
          - Pattern: `^[a-zA-Z0-9_-]+$`
        - **ao_keychain** (`string`) - Ao Keychain (String)
        - **ao_include_tcp_options** (`boolean`) - Ao Include Tcp Options (Boolean)
        - **ao_accept_mismatch_connections** (`boolean`) - Ao Accept Mismatch Connections (Boolean)
      - **peer_session_templates** (`array`) - Peer Session Templates (List - Object)

Elements:
- template_name (required)
- remote_as
- description
- disable_connect...
        - **template_name** (`string`) **(required)** - Template Name (String)
          - Pattern: `^[a-zA-Z0-9_-]+$`
        - **remote_as** (`object`) - Remote AS (Integer, String)
        - **description** (`string`) - Description (String)
        - **disable_connected_check** (`boolean`) - Disable Connected Check (Boolean)
        - **ebgp_multihop** (`boolean`) - Ebgp Multihop (Boolean)
        - **ebgp_multihop_max_hop** (`object`) - Ebgp Multihop Max Hop (Integer, String)
        - **update_source_interface_type** (`object`) - Update Source Interface Type (String, String)
        - **update_source_interface_id** (`object`) - Update Source Interface ID (String, Integer)
        - **inherit_peer_session** (`string`) - Inherit Peer Session (String)
          - Pattern: `^[a-zA-Z0-9_-]+$`
        - **ao_keychain** (`string`) - Ao Keychain (String)
        - **ao_include_tcp_options** (`boolean`) - Ao Include Tcp Options (Boolean)
        - **ao_accept_mismatch_connections** (`boolean`) - Ao Accept Mismatch Connections (Boolean)
      - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
      - **update_delay** (`object`) - Update Delay (Integer, String)
    - **eigrp_processes** (`array`) - Eigrp Processes (List - Object)

Elements:
- name (required)
- autonomous_system (required)
- vrf
- router_id
- networks...
      - **name** (`object`) **(required)** - Name (String, String)
      - **autonomous_system** (`object`) **(required)** - Autonomous System (Integer, String)
      - **vrf** (`string`) - VRF (String)
      - **router_id** (`object`) - Router ID (String, String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- ip (required)
- wildcard (required)
        - **ip** (`object`) **(required)** - IP (String, String)
        - **wildcard** (`object`) **(required)** - Wildcard (String, String)
      - **auto_summary** (`boolean`) - Auto Summary (Boolean)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **ospf_processes** (`array`) - OSPF Processes (List - Object)

Elements:
- id
- vrf
- bfd_all_interfaces
- default_information_originate
- default_info...
      - **id** (`object`) - ID (Integer, String)
      - **vrf** (`string`) - VRF (String)
      - **bfd_all_interfaces** (`boolean`) - BFD All Interfaces (Boolean)
      - **default_information_originate** (`boolean`) - Default Information Originate (Boolean)
      - **default_information_originate_always** (`boolean`) - Default Information Originate Always (Boolean)
      - **default_information_originate_metric** (`object`) - Default Information Originate Metric (Integer, String)
      - **default_information_originate_metric_type** (`object`) - Default Information Originate Metric Type (Integer, String)
      - **default_information_originate_route_map** (`string`) - Default Information Originate Route Map (String)
      - **default_metric** (`object`) - Default Metric (Integer, String)
      - **distance** (`object`) - Distance (Integer, String)
      - **domain_tag** (`object`) - Domain Tag (Integer, String)
      - **fast_reroute_per_prefix_enable_prefix_priority** (`object`) - Fast Reroute Per Prefix Enable Prefix Priority (String, String)
      - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
      - **log_adjacency_changes_detail** (`boolean`) - Log Adjacency Changes Detail (Boolean)
      - **max_metric_router_lsa** (`boolean`) - Max Metric Router LSA (Boolean)
      - **max_metric_router_lsa_external_lsa_metric** (`object`) - Max Metric Router LSA External LSA Metric (Integer, String)
      - **max_metric_router_lsa_include_stub** (`boolean`) - Max Metric Router LSA Include Stub (Boolean)
      - **max_metric_router_lsa_on_startup_time** (`object`) - Max Metric Router LSA On Startup Time (Integer, String)
      - **max_metric_router_lsa_on_startup_wait_for_bgp** (`boolean`) - Max Metric Router LSA On Startup Wait For BGP (Boolean)
      - **max_metric_router_lsa_summary_lsa_metric** (`object`) - Max Metric Router LSA Summary LSA Metric (Integer, String)
      - **mpls_ldp_autoconfig** (`boolean`) - Mpls Ldp Autoconfig (Boolean)
      - **mpls_ldp_sync** (`boolean`) - Mpls Ldp Sync (Boolean)
      - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip (required)
- priority
- cost
        - **ip** (`object`) **(required)** - IP (String, String)
        - **priority** (`object`) - Priority (Integer, String)
        - **cost** (`object`) - Cost (Integer, String)
      - **networks** (`array`) - Networks (List - Object)

Elements:
- ip (required)
- wildcard
- area
        - **ip** (`object`) **(required)** - IP (String, String)
        - **wildcard** (`object`) - Wildcard (String, String)
        - **area** (`object`) - Area (String, Integer)
      - **nsf_cisco** (`boolean`) - Nsf Cisco (Boolean)
      - **nsf_cisco_enforce_global** (`boolean`) - Nsf Cisco Enforce Global (Boolean)
      - **nsf_ietf** (`boolean`) - Nsf Ietf (Boolean)
      - **nsf_ietf_restart_interval** (`object`) - Nsf Ietf Restart Interval (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
      - **redistribute** (`object`) - Redistribute (Object)

Elements:
- connected
- connected_metric
- connected_metric_type
- connected_route_map
- connecte...
        - **connected** (`boolean`) - Connected (Boolean)
        - **connected_metric** (`object`) - Connected Metric (Integer, String)
        - **connected_metric_type** (`object`) - Connected Metric Type (Integer, String)
        - **connected_route_map** (`string`) - Connected Route Map (String)
        - **connected_tag** (`object`) - Connected Tag (Integer, String)
        - **static** (`boolean`) - Static (Boolean)
        - **static_metric** (`object`) - Static Metric (Integer, String)
        - **static_metric_type** (`object`) - Static Metric Type (Integer, String)
        - **static_route_map** (`string`) - Static Route Map (String)
        - **static_tag** (`object`) - Static Tag (Integer, String)
        - **ospf** (`array`) - OSPF (List - Object)

Elements:
- process_id (required)
- match_internal
- match_external_1
- match_external_2
- match_n...
          - **process_id** (`object`) **(required)** - Process ID (Integer, String)
          - **match_internal** (`boolean`) - Match Internal (Boolean)
          - **match_external_1** (`boolean`) - Match External 1 (Boolean)
          - **match_external_2** (`boolean`) - Match External 2 (Boolean)
          - **match_nssa_external_1** (`boolean`) - Match Nssa External 1 (Boolean)
          - **match_nssa_external_2** (`boolean`) - Match Nssa External 2 (Boolean)
          - **metric** (`object`) - Metric (Integer, String)
          - **metric_type** (`object`) - Metric Type (Integer, String)
          - **route_map** (`string`) - Route Map (String)
          - **tag** (`object`) - Tag (Integer, String)
          - **vrf** (`string`) - VRF (String)
      - **router_id** (`object`) - Router ID (String, String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
      - **summary_addresses** (`array`) - Summary Addresses (List - Object)

Elements:
- ip (required)
- mask
        - **ip** (`object`) **(required)** - IP (String, String)
        - **mask** (`object`) - Mask (String, String)
      - **areas** (`array`) - Areas (List - Object)

Elements:
- id
- authentication_message_digest
- nssa
- nssa_default_information_originate
- nssa...
        - **id** (`object`) - ID (String, Integer)
        - **authentication_message_digest** (`boolean`) - Authentication Message Digest (Boolean)
        - **nssa** (`boolean`) - Nssa (Boolean)
        - **nssa_default_information_originate** (`boolean`) - Nssa Default Information Originate (Boolean)
        - **nssa_default_information_originate_metric** (`object`) - Nssa Default Information Originate Metric (Integer, String)
        - **nssa_default_information_originate_metric_type** (`object`) - Nssa Default Information Originate Metric Type (Integer, String)
        - **nssa_no_summary** (`boolean`) - Nssa No Summary (Boolean)
        - **nssa_no_redistribution** (`boolean`) - Nssa No Redistribution (Boolean)
      - **passive_interface_default** (`boolean`) - Passive Interface Default (Boolean)
      - **auto_cost_reference_bandwidth** (`object`) - Auto Cost Reference Bandwidth (Integer, String)
      - **passive_interfaces** (`array`) - Passive Interfaces (List - Object)

Elements:
- interface_type
- interface_id
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
      - **non_passive_interfaces** (`array`) - Non Passive Interfaces (List - Object)

Elements:
- interface_type
- interface_id
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
      - **distribute_list_in** (`string`) - Distribute List In (String)
      - **distribute_list_out** (`string`) - Distribute List Out (String)
    - **isis_processes** (`array`) - ISIS Processes (List - Object)

Elements:
- area_tag (required)
- nets
- metric_style_wide
- metric_style_narrow
- metri...
      - **area_tag** (`object`) **(required)** - Area Tag (String, String)
      - **nets** (`array`) - Nets (List - Object)

Elements:
- tag (required)
        - **tag** (`object`) **(required)** - Tag (String, String)
      - **metric_style_wide** (`boolean`) - Metric Style Wide (Boolean)
      - **metric_style_narrow** (`boolean`) - Metric Style Narrow (Boolean)
      - **metric_style_transition** (`boolean`) - Metric Style Transition (Boolean)
      - **log_adjacency_changes** (`boolean`) - Log Adjacency Changes (Boolean)
      - **log_adjacency_changes_all** (`boolean`) - Log Adjacency Changes All (Boolean)
    - **static_routes** (`array`) - Static Routes (List - Object)

Elements:
- prefix (required)
- mask (required)
- vrf
- next_hops
      - **prefix** (`object`) **(required)** - Prefix (String, String)
      - **mask** (`object`) **(required)** - Mask (String, String)
      - **vrf** (`string`) - VRF (String)
      - **next_hops** (`array`) - Next Hops (List - Object)

Elements:
- ip (required)
- interface_type
- interface_id
- distance
- global
- name
- perman...
        - **ip** (`object`) **(required)** - IP (String, String)
        - **interface_type** (`object`) - Interface Type (String, String)
        - **interface_id** (`object`) - Interface ID (String, Integer)
        - **distance** (`object`) - Distance (Integer, String)
        - **global** (`boolean`) - Global (Boolean)
        - **name** (`string`) - Name (String)
        - **permanent** (`boolean`) - Permanent (Boolean)
        - **tag** (`object`) - Tag (Integer, String)
        - **track_id** (`object`) - Track ID (Integer, String)
  - **service_templates** (`array`) - Service Templates (List - Object)

Elements:
- name (required)
- access_groups
- inactivity_timer
- inactivity_timer_pro...
    - **name** (`string`) **(required)** - Name (String)
    - **access_groups** (`object`) - Access Groups (Array, String)
    - **inactivity_timer** (`object`) - Inactivity Timer (Integer, String)
    - **inactivity_timer_probe** (`boolean`) - Inactivity Timer Probe (Boolean)
    - **vlan** (`object`) - Vlan (Integer, String)
    - **voice_vlan** (`boolean`) - Voice Vlan (Boolean)
    - **linksec_policy** (`object`) - Linksec Policy (String, String)
    - **sgt** (`object`) - SGT (Integer, String)
    - **absolute_timer** (`object`) - Absolute Timer (Integer, String)
    - **description** (`string`) - Description (String)
    - **interface_templates** (`object`) - Interface Templates (Array, String)
    - **tunnel_capwap_name** (`string`) - Tunnel Capwap Name (String)
    - **vnid** (`string`) - Vnid (String)
    - **redirect_append_client_mac** (`string`) - Redirect Append Client MAC (String)
    - **redirect_append_switch_mac** (`string`) - Redirect Append Switch MAC (String)
    - **redirect_url** (`string`) - Redirect Url (String)
    - **redirect_url_match_acl** (`string`) - Redirect Url Match ACL (String)
    - **redirect_url_match_action** (`object`) - Redirect Url Match Action (String, String)
    - **dns_acl_preauth** (`string`) - DNS ACL Preauth (String)
    - **service_policy_qos_input** (`string`) - Service Policy QoS Input (String)
    - **service_policy_qos_output** (`string`) - Service Policy QoS Output (String)
    - **tags** (`object`) - Tags (Array, String)
    - **mdns_service_policy** (`string`) - Mdns Service Policy (String)
  - **service** (`object`) - Service (Object)

Elements:
- pad
- password_encryption
- password_recovery
- timestamps
- dhcp
- dhcp_config
- tcp_keep...
    - **pad** (`boolean`) - Pad (Boolean)
    - **password_encryption** (`boolean`) - Password Encryption (Boolean)
    - **password_recovery** (`boolean`) - Password Recovery (Boolean)
    - **timestamps** (`object`) - Timestamps (Object)

Elements:
- enable
- debug
- debug_datetime
- debug_datetime_msec
- debug_datetime_localtime
- debu...
      - **enable** (`boolean`) - Enable (Boolean)
      - **debug** (`boolean`) - Debug (Boolean)
      - **debug_datetime** (`boolean`) - Debug Datetime (Boolean)
      - **debug_datetime_msec** (`boolean`) - Debug Datetime Msec (Boolean)
      - **debug_datetime_localtime** (`boolean`) - Debug Datetime Localtime (Boolean)
      - **debug_datetime_show_timezone** (`boolean`) - Debug Datetime Show Timezone (Boolean)
      - **debug_datetime_year** (`boolean`) - Debug Datetime Year (Boolean)
      - **debug_uptime** (`boolean`) - Debug Uptime (Boolean)
      - **log** (`boolean`) - Log (Boolean)
      - **log_datetime** (`boolean`) - Log Datetime (Boolean)
      - **log_datetime_msec** (`boolean`) - Log Datetime Msec (Boolean)
      - **log_datetime_localtime** (`boolean`) - Log Datetime Localtime (Boolean)
      - **log_datetime_show_timezone** (`boolean`) - Log Datetime Show Timezone (Boolean)
      - **log_datetime_year** (`boolean`) - Log Datetime Year (Boolean)
      - **log_uptime** (`boolean`) - Log Uptime (Boolean)
    - **dhcp** (`boolean`) - DHCP (Boolean)
    - **dhcp_config** (`boolean`) - DHCP Config (Boolean)
    - **tcp_keepalives_in** (`boolean`) - Tcp Keepalives In (Boolean)
    - **tcp_keepalives_out** (`boolean`) - Tcp Keepalives Out (Boolean)
    - **compress_config** (`boolean`) - Compress Config (Boolean)
    - **sequence_numbers** (`boolean`) - Sequence Numbers (Boolean)
    - **call_home** (`boolean`) - Call Home (Boolean)
  - **snmp_server** (`object`) - SNMP Server (Object)

Elements:
- groups
- users
- chassis_id
- contact
- ifindex_persist
- location
- packet_size
- que...
    - **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- v3_security_levels
      - **name** (`string`) **(required)** - Name (String)
      - **v3_security_levels** (`array`) - V3 Security Levels (List - Object)

Elements:
- security_level (required)
- context_node
- match_node
- read_node
- writ...
        - **security_level** (`string`) **(required)** - Security Level (String)
        - **context_node** (`string`) - Context Node (String)
        - **match_node** (`object`) - Match Node (String, String)
        - **read_node** (`string`) - Read Node (String)
        - **write_node** (`string`) - Write Node (String)
        - **notify_node** (`string`) - Notify Node (String)
        - **access_ipv6_acl** (`string`) - Access IPv6 ACL (String)
        - **access_standard_acl** (`object`) - Access Standard ACL (Integer, String)
        - **access_acl_name** (`string`) - Access ACL Name (String)
    - **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- group (required)
- v3_authentication (required)
      - **name** (`string`) **(required)** - Name (String)
      - **group** (`string`) **(required)** - Group (String)
      - **v3_authentication** (`object`) **(required)** - V3 Authentication (Object)

Elements:
- algorithm (required)
- password (required)
- access
- privacy
        - **algorithm** (`object`) **(required)** - Algorithm (String, String)
        - **password** (`string`) **(required)** - Password (String)
        - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **ipv6_acl** (`string`) - IPv6 ACL (String)
          - **standard_acl** (`object`) - Standard ACL (Integer, String)
          - **acl_name** (`string`) - ACL Name (String)
        - **privacy** (`object`) - Privacy (Object)

Elements:
- aes
- des
- des3
          - **aes** (`object`) - Aes (Object)

Elements:
- enable
- algorithm
- password
- access
            - **enable** (`boolean`) - Enable (Boolean)
            - **algorithm** (`object`) - Algorithm (String, String)
            - **password** (`string`) - Password (String)
            - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **des** (`object`) - Des (Object)

Elements:
- enable
- password
- access
            - **enable** (`boolean`) - Enable (Boolean)
            - **password** (`string`) - Password (String)
            - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
          - **des3** (`object`) - Des3 (Object)

Elements:
- enable
- password
- access
            - **enable** (`boolean`) - Enable (Boolean)
            - **password** (`string`) - Password (String)
            - **access** (`object`) - Access (Object)

Elements:
- ipv6_acl
- standard_acl
- acl_name
    - **chassis_id** (`string`) - Chassis ID (String)
    - **contact** (`string`) - Contact (String)
    - **ifindex_persist** (`boolean`) - Ifindex Persist (Boolean)
    - **location** (`string`) - Location (String)
    - **packet_size** (`object`) - Packet Size (Integer, String)
    - **queue_length** (`object`) - Queue Length (Integer, String)
    - **enable_logging_getop** (`boolean`) - Enable Logging Getop (Boolean)
    - **enable_logging_setop** (`boolean`) - Enable Logging Setop (Boolean)
    - **enable_informs** (`boolean`) - Enable Informs (Boolean)
    - **enable_traps** (`boolean`) - Enable Traps (Boolean)
    - **hosts** (`array`) - Hosts (List - Object)

Elements:
- ip (required)
- vrf
- community
- user
- version
- encryption
- security_level
      - **ip** (`object`) **(required)** - IP (String, String)
      - **vrf** (`string`) - VRF (String)
      - **community** (`string`) - Community (String)
      - **user** (`string`) - User (String)
      - **version** (`object`) - Version (String, String)
      - **encryption** (`object`) - Encryption (String, String)
      - **security_level** (`object`) - Security Level (String, String)
    - **system_shutdown** (`boolean`) - System Shutdown (Boolean)
    - **source_interface_informs_type** (`object`) - Source Interface Informs Type (String, String)
    - **source_interface_informs_id** (`string`) - Source Interface Informs ID (String)
    - **source_interface_traps_type** (`object`) - Source Interface Traps Type (String, String)
    - **source_interface_traps_id** (`string`) - Source Interface Traps ID (String)
    - **traps** (`object`) - Traps (Object)

Elements:
- snmp_authentication
- snmp_coldstart
- snmp_linkdown
- snmp_linkup
- snmp_warmstart
- flowmo...
      - **snmp_authentication** (`boolean`) - SNMP Authentication (Boolean)
      - **snmp_coldstart** (`boolean`) - SNMP Coldstart (Boolean)
      - **snmp_linkdown** (`boolean`) - SNMP Linkdown (Boolean)
      - **snmp_linkup** (`boolean`) - SNMP Linkup (Boolean)
      - **snmp_warmstart** (`boolean`) - SNMP Warmstart (Boolean)
      - **flowmon** (`boolean`) - Flowmon (Boolean)
      - **entity_perf_throughput_notif** (`boolean`) - Entity Perf Throughput Notif (Boolean)
      - **call_home_message_send_fail** (`boolean`) - Call Home Message Send Fail (Boolean)
      - **call_home_server_fail** (`boolean`) - Call Home Server Fail (Boolean)
      - **tty** (`boolean`) - Tty (Boolean)
      - **ospfv3_config_state_change** (`boolean`) - Ospfv3 Config State Change (Boolean)
      - **ospfv3_config_errors** (`boolean`) - Ospfv3 Config Errors (Boolean)
      - **ospf_config_retransmit** (`boolean`) - OSPF Config Retransmit (Boolean)
      - **ospf_config_lsa** (`boolean`) - OSPF Config LSA (Boolean)
      - **ospf_nssa_trans_change** (`boolean`) - OSPF Nssa Trans Change (Boolean)
      - **ospf_shamlink_interface** (`boolean`) - OSPF Shamlink Interface (Boolean)
      - **ospf_shamlink_neighbor** (`boolean`) - OSPF Shamlink Neighbor (Boolean)
      - **ospf_errors_enable** (`boolean`) - OSPF Errors Enable (Boolean)
      - **ospf_retransmit_enable** (`boolean`) - OSPF Retransmit Enable (Boolean)
      - **ospf_lsa_enable** (`boolean`) - OSPF LSA Enable (Boolean)
      - **eigrp** (`boolean`) - Eigrp (Boolean)
      - **auth_framework_sec_violation** (`boolean`) - Auth Framework Sec Violation (Boolean)
      - **rep** (`boolean`) - Rep (Boolean)
      - **vtp** (`boolean`) - Vtp (Boolean)
      - **vlancreate** (`boolean`) - Vlancreate (Boolean)
      - **vlandelete** (`boolean`) - Vlandelete (Boolean)
      - **port_security** (`boolean`) - Port Security (Boolean)
      - **license** (`boolean`) - License (Boolean)
      - **smart_license** (`boolean`) - Smart License (Boolean)
      - **cpu_threshold** (`boolean`) - Cpu Threshold (Boolean)
      - **memory_bufferpeak** (`boolean`) - Memory Bufferpeak (Boolean)
      - **stackwise** (`boolean`) - Stackwise (Boolean)
      - **udld_link_fail_rpt** (`boolean`) - Udld Link Fail Rpt (Boolean)
      - **udld_status_change** (`boolean`) - Udld Status Change (Boolean)
      - **fru_ctrl** (`boolean`) - Fru Ctrl (Boolean)
      - **flash_insertion** (`boolean`) - Flash Insertion (Boolean)
      - **flash_removal** (`boolean`) - Flash Removal (Boolean)
      - **flash_lowspace** (`boolean`) - Flash Lowspace (Boolean)
      - **energywise** (`boolean`) - Energywise (Boolean)
      - **power_ethernet_group** (`boolean`) - Power Ethernet Group (Boolean)
      - **power_ethernet_police** (`boolean`) - Power Ethernet Police (Boolean)
      - **entity** (`boolean`) - Entity (Boolean)
      - **pw_vc** (`boolean`) - Pw Vc (Boolean)
      - **envmon** (`boolean`) - Envmon (Boolean)
      - **cef_resource_failure** (`boolean`) - Cef Resource Failure (Boolean)
      - **cef_peer_state_change** (`boolean`) - Cef Peer State Change (Boolean)
      - **cef_peer_fib_state_change** (`boolean`) - Cef Peer Fib State Change (Boolean)
      - **cef_inconsistency** (`boolean`) - Cef Inconsistency (Boolean)
      - **isis** (`boolean`) - ISIS (Boolean)
      - **ipsla** (`boolean`) - Ipsla (Boolean)
      - **bgp** (`boolean`) - BGP (Boolean)
      - **cbgp2** (`boolean`) - Cbgp2 (Boolean)
      - **entity_diag_boot_up_fail** (`boolean`) - Entity Diag Boot Up Fail (Boolean)
      - **entity_diag_hm_test_recover** (`boolean`) - Entity Diag Hm Test Recover (Boolean)
      - **entity_diag_hm_thresh_reached** (`boolean`) - Entity Diag Hm Thresh Reached (Boolean)
      - **entity_diag_scheduled_test_fail** (`boolean`) - Entity Diag Scheduled Test Fail (Boolean)
      - **bfd** (`boolean`) - BFD (Boolean)
      - **ike_policy_add** (`boolean`) - Ike Policy Add (Boolean)
      - **ike_policy_delete** (`boolean`) - Ike Policy Delete (Boolean)
      - **ike_tunnel_start** (`boolean`) - Ike Tunnel Start (Boolean)
      - **ike_tunnel_stop** (`boolean`) - Ike Tunnel Stop (Boolean)
      - **ipsec_cryptomap_add** (`boolean`) - Ipsec Cryptomap Add (Boolean)
      - **ipsec_cryptomap_attach** (`boolean`) - Ipsec Cryptomap Attach (Boolean)
      - **ipsec_cryptomap_delete** (`boolean`) - Ipsec Cryptomap Delete (Boolean)
      - **ipsec_cryptomap_detach** (`boolean`) - Ipsec Cryptomap Detach (Boolean)
      - **ipsec_tunnel_start** (`boolean`) - Ipsec Tunnel Start (Boolean)
      - **ipsec_tunnel_stop** (`boolean`) - Ipsec Tunnel Stop (Boolean)
      - **ipsec_too_many_sas** (`boolean`) - Ipsec Too Many Sas (Boolean)
      - **config_copy** (`boolean`) - Config Copy (Boolean)
      - **config** (`boolean`) - Config (Boolean)
      - **config_ctid** (`boolean`) - Config Ctid (Boolean)
      - **dhcp** (`boolean`) - DHCP (Boolean)
      - **event_manager** (`boolean`) - Event Manager (Boolean)
      - **hsrp** (`boolean`) - Hsrp (Boolean)
      - **ip_multicast** (`boolean`) - IP Multicast (Boolean)
      - **msdp** (`boolean`) - Msdp (Boolean)
      - **ospf_config_state_change** (`boolean`) - OSPF Config State Change (Boolean)
      - **ospf_config_errors** (`boolean`) - OSPF Config Errors (Boolean)
      - **pim_invalid_pim_message** (`boolean`) - Pim Invalid Pim Message (Boolean)
      - **pim_neighbor_change** (`boolean`) - Pim Neighbor Change (Boolean)
      - **pim_rp_mapping_change** (`boolean`) - Pim Rp Mapping Change (Boolean)
      - **bridge_newroot** (`boolean`) - Bridge Newroot (Boolean)
      - **bridge_topologychange** (`boolean`) - Bridge Topologychange (Boolean)
      - **stpx_inconsistency** (`boolean`) - Stpx Inconsistency (Boolean)
      - **stpx_root_inconsistency** (`boolean`) - Stpx Root Inconsistency (Boolean)
      - **stpx_loop_inconsistency** (`boolean`) - Stpx Loop Inconsistency (Boolean)
      - **syslog** (`boolean`) - Syslog (Boolean)
      - **bgp_cbgp2** (`boolean`) - BGP Cbgp2 (Boolean)
      - **nhrp_nhs** (`boolean`) - Nhrp Nhs (Boolean)
      - **nhrp_nhc** (`boolean`) - Nhrp Nhc (Boolean)
      - **nhrp_nhp** (`boolean`) - Nhrp Nhp (Boolean)
      - **nhrp_quota_exceeded** (`boolean`) - Nhrp Quota Exceeded (Boolean)
      - **mpls_traffic_eng** (`boolean`) - Mpls Traffic Eng (Boolean)
      - **mpls_vpn** (`boolean`) - Mpls VPN (Boolean)
      - **mpls_rfc_ldp** (`boolean`) - Mpls Rfc Ldp (Boolean)
      - **mpls_ldp** (`boolean`) - Mpls Ldp (Boolean)
      - **fast_reroute_protected** (`boolean`) - Fast Reroute Protected (Boolean)
      - **local_auth** (`boolean`) - Local Auth (Boolean)
      - **vlan_membership** (`boolean`) - Vlan Membership (Boolean)
      - **errdisable** (`boolean`) - Errdisable (Boolean)
      - **rf** (`boolean`) - Rf (Boolean)
      - **transceiver_all** (`boolean`) - Transceiver All (Boolean)
      - **bulkstat_collection** (`boolean`) - Bulkstat Collection (Boolean)
      - **bulkstat_transfer** (`boolean`) - Bulkstat Transfer (Boolean)
      - **mac_notification_change** (`boolean`) - MAC Notification Change (Boolean)
      - **mac_notification_move** (`boolean`) - MAC Notification Move (Boolean)
      - **mac_notification_threshold** (`boolean`) - MAC Notification Threshold (Boolean)
      - **vrfmib_vrf_up** (`boolean`) - VRFmib VRF Up (Boolean)
      - **vrfmib_vrf_down** (`boolean`) - VRFmib VRF Down (Boolean)
      - **vrfmib_vnet_trunk_up** (`boolean`) - Vrfmib Vnet Trunk Up (Boolean)
      - **vrfmib_vnet_trunk_down** (`boolean`) - Vrfmib Vnet Trunk Down (Boolean)
      - **aaa_server** (`boolean`) - AAA Server (Boolean)
      - **adslline** (`boolean`) - Adslline (Boolean)
      - **alarm_type** (`string`) - Alarm Type (String)
      - **casa** (`boolean`) - Casa (Boolean)
      - **cnpd** (`boolean`) - Cnpd (Boolean)
      - **dial** (`boolean`) - Dial (Boolean)
      - **dlsw** (`boolean`) - Dlsw (Boolean)
      - **ds1** (`boolean`) - Ds1 (Boolean)
      - **dsp_card_status** (`boolean`) - Dsp Card Status (Boolean)
      - **dsp_oper_state** (`boolean`) - Dsp Oper State (Boolean)
      - **ether_oam** (`boolean`) - Ether Oam (Boolean)
      - **ethernet_cfm_alarm** (`boolean`) - Ethernet Cfm Alarm (Boolean)
      - **ethernet_cfm_cc_config** (`boolean`) - Ethernet Cfm Cc Config (Boolean)
      - **ethernet_cfm_cc_cross_connect** (`boolean`) - Ethernet Cfm Cc Cross Connect (Boolean)
      - **ethernet_cfm_cc_loop** (`boolean`) - Ethernet Cfm Cc Loop (Boolean)
      - **ethernet_cfm_cc_mep_down** (`boolean`) - Ethernet Cfm Cc Mep Down (Boolean)
      - **ethernet_cfm_cc_mep_up** (`boolean`) - Ethernet Cfm Cc Mep Up (Boolean)
      - **ethernet_cfm_crosscheck_mep_missing** (`boolean`) - Ethernet Cfm Crosscheck Mep Missing (Boolean)
      - **ethernet_cfm_crosscheck_mep_unknown** (`boolean`) - Ethernet Cfm Crosscheck Mep Unknown (Boolean)
      - **ethernet_cfm_crosscheck_service_up** (`boolean`) - Ethernet Cfm Crosscheck Service Up (Boolean)
      - **ethernet_evc_create** (`boolean`) - Ethernet Evc Create (Boolean)
      - **ethernet_evc_delete** (`boolean`) - Ethernet Evc Delete (Boolean)
      - **ethernet_evc_status** (`boolean`) - Ethernet Evc Status (Boolean)
      - **firewall_serverstatus** (`boolean`) - Firewall Serverstatus (Boolean)
      - **frame_relay_config_bundle_mismatch** (`boolean`) - Frame Relay Config Bundle Mismatch (Boolean)
      - **frame_relay_config_only** (`boolean`) - Frame Relay Config Only (Boolean)
      - **frame_relay_config_subif_configs** (`boolean`) - Frame Relay Config Subif Configs (Boolean)
      - **frame_relay_multilink_bundle_mismatch** (`boolean`) - Frame Relay Multilink Bundle Mismatch (Boolean)
      - **frame_relay_subif_count** (`object`) - Frame Relay Subif Count (Integer, String)
      - **frame_relay_subif_interval** (`object`) - Frame Relay Subif Interval (Integer, String)
      - **ip_local_pool** (`boolean`) - IP Local Pool (Boolean)
      - **isdn_call_information** (`boolean`) - Isdn Call Information (Boolean)
      - **isdn_chan_not_avail** (`boolean`) - Isdn Chan Not Avail (Boolean)
      - **isdn_ietf** (`boolean`) - Isdn Ietf (Boolean)
      - **isdn_layer2** (`boolean`) - Isdn Layer2 (Boolean)
      - **l2tun_pseudowire_status** (`boolean`) - L2Tun Pseudowire Status (Boolean)
      - **l2tun_session** (`boolean`) - L2Tun Session (Boolean)
      - **l2tun_tunnel** (`boolean`) - L2Tun Tunnel (Boolean)
      - **lisp** (`boolean`) - Lisp (Boolean)
      - **mpls** (`boolean`) - Mpls (Boolean)
      - **mpls_rfc** (`boolean`) - Mpls Rfc (Boolean)
      - **mvpn** (`boolean`) - Mvpn (Boolean)
      - **pfr** (`boolean`) - Pfr (Boolean)
      - **pimstdmib_interface_election** (`boolean`) - Pimstdmib Interface Election (Boolean)
      - **pimstdmib_invalid_join_prune** (`boolean`) - Pimstdmib Invalid Join Prune (Boolean)
      - **pimstdmib_invalid_register** (`boolean`) - Pimstdmib Invalid Register (Boolean)
      - **pimstdmib_neighbor_loss** (`boolean`) - Pimstdmib Neighbor Loss (Boolean)
      - **pimstdmib_rp_mapping_change** (`boolean`) - Pimstdmib Rp Mapping Change (Boolean)
      - **pki** (`boolean`) - PKI (Boolean)
      - **pppoe** (`boolean`) - Pppoe (Boolean)
      - **resource_policy** (`boolean`) - Resource Policy (Boolean)
      - **rsvp** (`boolean`) - Rsvp (Boolean)
      - **sonet** (`boolean`) - Sonet (Boolean)
      - **srp** (`boolean`) - Srp (Boolean)
      - **vdsl2line** (`boolean`) - Vdsl2Line (Boolean)
      - **voice** (`boolean`) - Voice (Boolean)
      - **vrrp** (`boolean`) - Vrrp (Boolean)
      - **entity_qfp_mem_res_thresh** (`boolean`) - Entity Qfp Mem Res Thresh (Boolean)
      - **entity_qfp_throughput_notif** (`boolean`) - Entity Qfp Throughput Notif (Boolean)
      - **entity_sensor** (`boolean`) - Entity Sensor (Boolean)
      - **entity_state** (`boolean`) - Entity State (Boolean)
    - **snmp_communities** (`array`) - SNMP Communities (List - Object)

Elements:
- name (required)
- view
- permission
- ipv6_acl
- ipv4_acl
      - **name** (`string`) **(required)** - Name (String)
      - **view** (`string`) - View (String)
      - **permission** (`object`) - Permission (String, String)
      - **ipv6_acl** (`string`) - IPv6 ACL (String)
      - **ipv4_acl** (`string`) - Ipv4 ACL (String)
    - **contexts** (`object`) - Contexts (Array, String)
    - **views** (`array`) - Views (List - Object)

Elements:
- name (required)
- mib (required)
- scope
      - **name** (`string`) **(required)** - Name (String)
      - **mib** (`string`) **(required)** - Mib (String)
      - **scope** (`object`) - Scope (String, String)
  - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- mode
- logging
- loopguard_default
- portfast_default
- portfast_bpduguard_default
-...
    - **mode** (`object`) - Mode (String, String)
    - **logging** (`boolean`) - Logging (Boolean)
    - **loopguard_default** (`boolean`) - Loopguard Default (Boolean)
    - **portfast_default** (`boolean`) - Portfast Default (Boolean)
    - **portfast_bpduguard_default** (`boolean`) - Portfast Bpduguard Default (Boolean)
    - **extend_system_id** (`boolean`) - Extend System ID (Boolean)
    - **mst_instances** (`array`) - MST Instances (List - Object)

Elements:
- id (required)
- vlans
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
        - **ids** (`object`) - Ids (Array, String)
        - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- id
- vlans
- priority
      - **id** (`object`) - ID (Integer, String)
      - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
        - **ids** (`object`) - Ids (Array, String)
        - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
      - **priority** (`object`) - Priority (Integer, String)
    - **disabled** (`object`) - Disabled (Object)

Elements:
- vlans
      - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
        - **ids** (`object`) - Ids (Array, String)
        - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
  - **stackwise_virtual** (`object`) - Stackwise Virtual (Object)

Elements:
- domain (required)
- dual_active_detection_pagp
- dual_active_detection_pagp_trus...
    - **domain** (`object`) **(required)** - Domain (Integer, String)
    - **dual_active_detection_pagp** (`boolean`) - Dual Active Detection Pagp (Boolean)
    - **dual_active_detection_pagp_trust_channel_group** (`object`) - Dual Active Detection Pagp Trust Channel Group (Integer, String)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- type (required)
- id (required)
- link
- dual_active_detection
      - **type** (`object`) **(required)** - Type (String, String)
      - **id** (`string`) **(required)** - ID (String)
      - **link** (`object`) - Link (Integer, String)
      - **dual_active_detection** (`boolean`) - Dual Active Detection (Boolean)
  - **system** (`object`) - System (Object)

Elements:
- hostname
- ip_bgp_community_new_format
- ip_routing
- ipv6_unicast_routing
- mtu
- ip_sourc...
    - **hostname** (`string`) - Hostname (String)
      - Pattern: `^[^\s]*$`
    - **ip_bgp_community_new_format** (`boolean`) - IP BGP Community New Format (Boolean)
    - **ip_routing** (`boolean`) - IP Routing (Boolean)
    - **ipv6_unicast_routing** (`boolean`) - IPv6 Unicast Routing (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
    - **ip_source_route** (`boolean`) - IP Source Route (Boolean)
    - **ip_domain_lookup** (`boolean`) - IP Domain Lookup (Boolean)
    - **ip_domain_lookup_nsap** (`boolean`) - IP Domain Lookup Nsap (Boolean)
    - **ip_domain_lookup_recursive** (`boolean`) - IP Domain Lookup Recursive (Boolean)
    - **ip_domain_lookup_vrfs** (`array`) - IP Domain Lookup VRFs (List - Object)

Elements:
- vrf (required)
- source_interface_type
- source_interface_id
      - **vrf** (`string`) **(required)** - VRF (String)
        - Pattern: `^[^\s]*$`
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
    - **ip_domain_name** (`string`) - IP Domain Name (String)
      - Pattern: `^[^\s]*$`
    - **login_delay** (`object`) - Login Delay (Integer, String)
    - **login_on_failure** (`boolean`) - Login On Failure (Boolean)
    - **login_on_failure_log** (`boolean`) - Login On Failure Log (Boolean)
    - **login_on_success** (`boolean`) - Login On Success (Boolean)
    - **login_on_success_log** (`boolean`) - Login On Success Log (Boolean)
    - **ip_multicast_routing** (`boolean`) - IP Multicast Routing (Boolean)
    - **multicast_routing_switch** (`boolean`) - Multicast Routing Switch (Boolean)
    - **ip_multicast_routing_distributed** (`boolean`) - IP Multicast Routing Distributed (Boolean)
    - **multicast_routing_vrfs** (`array`) - Multicast Routing VRFs (List - Object)

Elements:
- vrf (required)
- distributed
      - **vrf** (`string`) **(required)** - VRF (String)
        - Pattern: `^[^\s]*$`
      - **distributed** (`boolean`) - Distributed (Boolean)
    - **ipv6_multicast_routing** (`boolean`) - IPv6 Multicast Routing (Boolean)
    - **access_session_mac_move_deny** (`boolean`) - Access Session MAC Move Deny (Boolean)
    - **archive** (`object`) - Archive (Object)

Elements:
- log_config_logging_enable
- log_config_logging_size
- maximum
- path
- time_period
- write...
      - **log_config_logging_enable** (`boolean`) - Log Config Logging Enable (Boolean)
      - **log_config_logging_size** (`object`) - Log Config Logging Size (Integer, String)
      - **maximum** (`object`) - Maximum (Integer, String)
      - **path** (`string`) - Path (String)
      - **time_period** (`object`) - Time Period (Integer, String)
      - **write_memory** (`boolean`) - Write Memory (Boolean)
    - **boot_system_bootfiles** (`array`) - Boot System Bootfiles (List - String)
    - **boot_system_flash_files** (`array`) - Boot System Flash Files (List - String)
    - **cisp_enable** (`boolean`) - Cisp Enable (Boolean)
    - **control_plane_service_policy_input** (`string`) - Control Plane Service Policy Input (String)
    - **diagnostic_bootup_level** (`object`) - Diagnostic Bootup Level (String, String)
    - **enable_secret** (`string`) - Enable Secret (String)
    - **enable_secret_level** (`object`) - Enable Secret Level (Integer, String)
    - **enable_secret_type** (`object`) - Enable Secret Type (String, String)
    - **epm_logging** (`boolean`) - Epm Logging (Boolean)
    - **ip_domain_lookup_source_interface_type** (`object`) - IP Domain Lookup Source Interface Type (String, String)
    - **ip_domain_lookup_source_interface_id** (`object`) - IP Domain Lookup Source Interface ID (String, Integer)
    - **ip_forward_protocol_nd** (`boolean`) - IP Forward Protocol ND (Boolean)
    - **ip_name_servers** (`array`) - IP Name Servers (List - String)
    - **ip_name_servers_vrf** (`array`) - IP Name Servers VRF (List - Object)

Elements:
- vrf (required)
- servers
      - **vrf** (`string`) **(required)** - VRF (String)
      - **servers** (`array`) - Servers (List - String)
    - **ip_radius_source_interface_type** (`object`) - IP Radius Source Interface Type (String, String)
    - **ip_radius_source_interface_id** (`object`) - IP Radius Source Interface ID (String, Integer)
    - **ip_radius_source_interface_vrf** (`string`) - IP Radius Source Interface VRF (String)
    - **ip_scp_server_enable** (`boolean`) - IP Scp Server Enable (Boolean)
    - **ssh** (`object`) - SSH (Object)

Elements:
- authentication_retries
- source_interface_type
- source_interface_id
- time_out
- version
- bu...
      - **authentication_retries** (`object`) - Authentication Retries (Integer, String)
      - **source_interface_type** (`object`) - Source Interface Type (String, String)
      - **source_interface_id** (`object`) - Source Interface ID (String, Integer)
      - **time_out** (`object`) - Time Out (Integer, String)
      - **version** (`object`) - Version (String, String)
      - **bulk_mode** (`boolean`) - Bulk Mode (Boolean)
      - **bulk_mode_window_size** (`object`) - Bulk Mode Window Size (Integer, String)
    - **ip_tacacs_source_interface_type** (`object`) - IP Tacacs Source Interface Type (String, String)
    - **ip_tacacs_source_interface_id** (`object`) - IP Tacacs Source Interface ID (String, Integer)
    - **ip_sla** (`object`) - IP Sla (Object)

Elements:
- entries
- schedules
      - **entries** (`array`) - Entries (List - Object)

Elements:
- number (required)
- icmp_echo_destination
- icmp_echo_source_ip
        - **number** (`object`) **(required)** - Number (Integer, String)
        - **icmp_echo_destination** (`object`) - Icmp Echo Destination (String, String)
        - **icmp_echo_source_ip** (`object`) - Icmp Echo Source IP (String, String)
      - **schedules** (`array`) - Schedules (List - Object)

Elements:
- entry_number (required)
- life
- start_time_now
        - **entry_number** (`object`) **(required)** - Entry Number (Integer, String)
        - **life** (`object`) - Life (Integer, String)
        - **start_time_now** (`boolean`) - Start Time Now (Boolean)
    - **ip_tacacs_source_interface_vrf** (`string`) - IP Tacacs Source Interface VRF (String)
    - **memory_free_low_watermark_processor** (`object`) - Memory Free Low Watermark Processor (Integer, String)
    - **pnp_profiles** (`array`) - Pnp Profiles (List - Object)

Elements:
- name (required)
- transport_https_ipv4_ipv4_address
- transport_https_ipv4_por...
      - **name** (`string`) **(required)** - Name (String)
      - **transport_https_ipv4_ipv4_address** (`object`) - Transport Https Ipv4 Ipv4 Address (String, String)
      - **transport_https_ipv4_port** (`object`) - Transport Https Ipv4 Port (Integer, String)
    - **redundancy** (`boolean`) - Redundancy (Boolean)
    - **redundancy_mode** (`object`) - Redundancy Mode (String, String)
    - **transceiver_type_all_monitoring** (`boolean`) - Transceiver Type All Monitoring (Boolean)
    - **http** (`object`) - Http (Object)

Elements:
- access_class
- active_session_modules
- secure_active_session_modules
- max_connections
- aut...
      - **access_class** (`object`) - Access Class (Integer, String)
      - **active_session_modules** (`string`) - Active Session Modules (String)
        - Pattern: `^[^\s]*$`
      - **secure_active_session_modules** (`string`) - Secure Active Session Modules (String)
        - Pattern: `^[^\s]*$`
      - **max_connections** (`object`) - Max Connections (Integer, String)
      - **authentication_aaa** (`boolean`) - Authentication AAA (Boolean)
      - **authentication_aaa_exec_authorization** (`string`) - Authentication AAA Exec Authorization (String)
        - Pattern: `^[^\s]*$`
      - **authentication_aaa_login_authentication** (`string`) - Authentication AAA Login Authentication (String)
        - Pattern: `^[^\s]*$`
      - **authentication_aaa_command_authorizations** (`array`) - Authentication AAA Command Authorizations (List - Object)

Elements:
- level (required)
- name
        - **level** (`object`) **(required)** - Level (Integer, String)
        - **name** (`string`) - Name (String)
          - Pattern: `^[^\s]*$`
      - **authentication_local** (`boolean`) - Authentication Local (Boolean)
      - **server** (`boolean`) - Server (Boolean)
      - **secure_server** (`boolean`) - Secure Server (Boolean)
      - **secure_trustpoint** (`string`) - Secure Trustpoint (String)
        - Pattern: `^[^\s]*$`
      - **tls_version** (`object`) - TLS Version (String, String)
      - **client_secure_trustpoint** (`string`) - Client Secure Trustpoint (String)
        - Pattern: `^[^\s]*$`
      - **client_source_interface_type** (`object`) - Client Source Interface Type (String, String)
      - **client_source_interface_id** (`object`) - Client Source Interface ID (String, Integer)
    - **ip_hosts** (`array`) - IP Hosts (List - Object)

Elements:
- name (required)
- ips (required)
- vrf
      - **name** (`string`) **(required)** - Name (String)
      - **ips** (`array`) **(required)** - IPs (List - String)
      - **vrf** (`string`) - VRF (String)
    - **subscriber_templating** (`boolean`) - Subscriber Templating (Boolean)
    - **call_home_contact_email** (`string`) - Call Home Contact Email (String)
    - **call_home_cisco_tac_1_profile_active** (`boolean`) - Call Home Cisco Tac 1 Profile Active (Boolean)
    - **call_home_cisco_tac_1_destination_transport_method** (`object`) - Call Home Cisco Tac 1 Destination Transport Method (String, String)
    - **ip_ftp_passive** (`boolean`) - IP Ftp Passive (Boolean)
    - **tftp_source_interface_type** (`object`) - Tftp Source Interface Type (String, String)
    - **tftp_source_interface_id** (`object`) - Tftp Source Interface ID (String, Integer)
    - **multilink_ppp_bundle_name** (`string`) - Multilink Ppp Bundle Name (String)
    - **ip_nbar_classification_dns_classify_by_domain** (`boolean`) - IP Nbar Classification DNS Classify By Domain (Boolean)
    - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- number (required)
- ip_sla_number
- ip_sla_reachability
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **ip_sla_number** (`object`) - IP Sla Number (Integer, String)
      - **ip_sla_reachability** (`boolean`) - IP Sla Reachability (Boolean)
    - **ip_multicast_route_limit** (`object`) - IP Multicast Route Limit (Integer, String)
    - **ip_domain_list_names** (`array`) - IP Domain List Names (List - String)
    - **ip_domain_list_vrf_domain** (`string`) - IP Domain List VRF Domain (String)
    - **ip_domain_list_vrf** (`string`) - IP Domain List VRF (String)
    - **ethernet_cfm_alarm_config_delay** (`object`) - Ethernet Cfm Alarm Config Delay (Integer, String)
    - **ethernet_cfm_alarm_config_reset** (`object`) - Ethernet Cfm Alarm Config Reset (Integer, String)
    - **standby_redirects** (`object`) - Standby Redirects (String, String)
    - **security_passwords_min_length** (`object`) - Security Passwords Min Length (Integer, String)
    - **platform** (`object`) - Platform (Object)

Elements:
- punt_keepalive_disable_kernel_core
- punt_keepalive_settings_fatal_count
- punt_keepalive...
      - **punt_keepalive_disable_kernel_core** (`boolean`) - Punt Keepalive Disable Kernel Core (Boolean)
      - **punt_keepalive_settings_fatal_count** (`object`) - Punt Keepalive Settings Fatal Count (Integer, String)
      - **punt_keepalive_settings_transmit_interval** (`object`) - Punt Keepalive Settings Transmit Interval (Integer, String)
      - **punt_keepalive_settings_warning_count** (`object`) - Punt Keepalive Settings Warning Count (Integer, String)
    - **cef_ipv4_include_ports_source** (`boolean`) - Cef Ipv4 Include Ports Source (Boolean)
    - **cef_ipv4_include_ports_destination** (`boolean`) - Cef Ipv4 Include Ports Destination (Boolean)
    - **cef_ipv6_include_ports_source** (`boolean`) - Cef IPv6 Include Ports Source (Boolean)
    - **cef_ipv6_include_ports_destination** (`boolean`) - Cef IPv6 Include Ports Destination (Boolean)
    - **port_channel_load_balance** (`object`) - Port Channel Load Balance (String, String)
    - **authentication_mac_move_permit** (`boolean`) - Authentication MAC Move Permit (Boolean)
    - **authentication_mac_move_deny_uncontrolled** (`boolean`) - Authentication MAC Move Deny Uncontrolled (Boolean)
    - **igmp_snooping_querier** (`boolean`) - IGMP Snooping Querier (Boolean)
    - **igmp_snooping_querier_version** (`object`) - IGMP Snooping Querier Version (Integer, String)
    - **igmp_snooping_querier_max_response_time** (`object`) - IGMP Snooping Querier Max Response Time (Integer, String)
    - **igmp_snooping_querier_timer_expiry** (`object`) - IGMP Snooping Querier Timer Expiry (Integer, String)
    - **ip_default_gateway** (`object`) - IP Default Gateway (String, String)
    - **mac_address_table_aging_time** (`object`) - MAC Address Table Aging Time (Integer, Integer, String)
    - **device_classifier** (`boolean`) - Device Classifier (Boolean)
    - **ipv6_mld_snooping** (`boolean`) - IPv6 Mld Snooping (Boolean)
    - **ipv6_mld_snooping_querier** (`boolean`) - IPv6 Mld Snooping Querier (Boolean)
    - **table_maps** (`array`) - Table Maps (List - Object)

Elements:
- name (required)
- default
- mappings
      - **name** (`string`) **(required)** - Name (String)
      - **default** (`object`) - Default (String, Integer, String)
      - **mappings** (`array`) - Mappings (List - Object)

Elements:
- from (required)
- to (required)
        - **from** (`object`) **(required)** - From (Integer, String)
        - **to** (`object`) **(required)** - To (Integer, String)
    - **power_redundancy_mode_combined** (`boolean`) - Power Redundancy Mode Combined (Boolean)
    - **power_supply_autolc_shutdown** (`boolean`) - Power Supply Autolc Shutdown (Boolean)
    - **power_supply_autolc_priority** (`object`) - Power Supply Autolc Priority (Array, String)
    - **switch_provision** (`array`) - Switch Provision (List - Object)

Elements:
- number (required)
- provision (required)
      - **number** (`object`) **(required)** - Number (Integer, String)
      - **provision** (`string`) **(required)** - Provision (String)
  - **templates** (`array`) - Templates (List - Object)

Elements:
- name (required)
- service_policy_type_control_subscriber
- service_policy_input
-...
    - **name** (`string`) **(required)** - Name (String)
    - **service_policy_type_control_subscriber** (`string`) - Service Policy Type Control Subscriber (String)
    - **service_policy_input** (`string`) - Service Policy Input (String)
    - **service_policy_output** (`string`) - Service Policy Output (String)
    - **source_template** (`string`) - Source Template (String)
    - **switchport** (`object`) - Switchport (Object)

Elements:
- enable
- mode
- nonegotiate
- block_unicast
- port_security
- port_security_aging_stati...
      - **enable** (`boolean`) - Enable (Boolean)
      - **mode** (`object`) - Mode (String, String)
      - **nonegotiate** (`boolean`) - Nonegotiate (Boolean)
      - **block_unicast** (`boolean`) - Block Unicast (Boolean)
      - **port_security** (`boolean`) - Port Security (Boolean)
      - **port_security_aging_static** (`boolean`) - Port Security Aging Static (Boolean)
      - **port_security_aging_time** (`object`) - Port Security Aging Time (Integer, String)
      - **port_security_aging_type** (`object`) - Port Security Aging Type (String, String)
      - **port_security_maximum_ranges** (`array`) - Port Security Maximum Ranges (List - Object)

Elements:
- range (required)
- vlan
- vlan_access
        - **range** (`object`) **(required)** - Range (Integer, String)
        - **vlan** (`boolean`) - Vlan (Boolean)
        - **vlan_access** (`boolean`) - Vlan Access (Boolean)
      - **port_security_violation_protect** (`boolean`) - Port Security Violation Protect (Boolean)
      - **port_security_violation_restrict** (`boolean`) - Port Security Violation Restrict (Boolean)
      - **port_security_violation_shutdown** (`boolean`) - Port Security Violation Shutdown (Boolean)
      - **access_vlan** (`object`) - Access Vlan (Integer, String)
      - **voice_vlan** (`object`) - Voice Vlan (Integer, String)
      - **private_vlan_host_association_primary_range** (`object`) - Private Vlan Host Association Primary Range (Integer, Integer, String)
      - **private_vlan_host_association_secondary_range** (`object`) - Private Vlan Host Association Secondary Range (Integer, Integer, String)
      - **trunk_allowed_vlans** (`object`) - Trunk Allowed Vlans (Object)

Elements:
- all
- none
- vlans
- add
- except
- remove
        - **all** (`boolean`) - All (Boolean)
        - **none** (`boolean`) - None (Boolean)
        - **vlans** (`object`) - Vlans (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
        - **add** (`object`) - Add (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
        - **except** (`object`) - Except (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
        - **remove** (`object`) - Remove (Object)

Elements:
- ids
- ranges
          - **ids** (`object`) - Ids (Array, String)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
      - **trunk_allowed_vlans_legacy** (`object`) - Trunk Allowed Vlans Legacy (Object)

Elements:
- ids
- ranges
        - **ids** (`object`) - Ids (Array, String)
        - **ranges** (`array`) - Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
      - **trunk_native_vlan_tag** (`boolean`) - Trunk Native Vlan Tag (Boolean)
      - **trunk_native_vlan_id** (`object`) - Trunk Native Vlan ID (Integer, String)
    - **spanning_tree** (`object`) - Spanning Tree (Object)

Elements:
- bpduguard
- service_policy
- portfast
- portfast_disable
- portfast_edge
- portfast_...
      - **bpduguard** (`boolean`) - Bpduguard (Boolean)
      - **service_policy** (`boolean`) - Service Policy (Boolean)
      - **portfast** (`boolean`) - Portfast (Boolean)
      - **portfast_disable** (`boolean`) - Portfast Disable (Boolean)
      - **portfast_edge** (`boolean`) - Portfast Edge (Boolean)
      - **portfast_network** (`boolean`) - Portfast Network (Boolean)
    - **storm_control** (`object`) - Storm Control (Object)

Elements:
- broadcast_level_pps_threshold
- broadcast_level_bps_threshold
- broadcast_level_thre...
      - **broadcast_level_pps_threshold** (`string`) - Broadcast Level PPS Threshold (String)
      - **broadcast_level_bps_threshold** (`object`) - Broadcast Level Bps Threshold (Number, String)
      - **broadcast_level_threshold** (`object`) - Broadcast Level Threshold (Number, String)
      - **multicast_level_pps_threshold** (`string`) - Multicast Level PPS Threshold (String)
      - **multicast_level_bps_threshold** (`object`) - Multicast Level Bps Threshold (Number, String)
      - **multicast_level_threshold** (`object`) - Multicast Level Threshold (Number, String)
      - **action_shutdown** (`boolean`) - Action Shutdown (Boolean)
      - **action_trap** (`boolean`) - Action Trap (Boolean)
    - **load_interval** (`object`) - Load Interval (Integer, String)
    - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- dhcp_snooping_limit_rate
- dhcp_snooping_trust
- access_group_in
- access_group_out
      - **dhcp_snooping_limit_rate** (`object`) - DHCP Snooping Limit Rate (Integer, String)
      - **dhcp_snooping_trust** (`boolean`) - DHCP Snooping Trust (Boolean)
      - **access_group_in** (`string`) - Access Group In (String)
      - **access_group_out** (`string`) - Access Group Out (String)
    - **subscriber_aging_inactivity_timer_value** (`object`) - Subscriber Aging Inactivity Timer Value (Integer, String)
    - **subscriber_aging_inactivity_timer_probe** (`boolean`) - Subscriber Aging Inactivity Timer Probe (Boolean)
    - **subscriber_aging_probe** (`boolean`) - Subscriber Aging Probe (Boolean)
    - **device_tracking** (`boolean`) - Device Tracking (Boolean)
    - **device_tracking_attached_policies** (`array`) - Device Tracking Attached Policies (List - Object)

Elements:
- name
- vlan_range (required)
      - **name** (`string`) - Name (String)
      - **vlan_range** (`string`) **(required)** - Vlan Range (String)
    - **device_tracking_vlan_range** (`string`) - Device Tracking Vlan Range (String)
    - **network_access_control** (`object`) - Network Access Control (Object)

Elements:
- dot1x_pae
- dot1x_max_reauth_req
- dot1x_max_req
- dot1x_timeout_tx_period
...
      - **dot1x_pae** (`object`) - Dot1X Pae (String, String)
      - **dot1x_max_reauth_req** (`object`) - Dot1X Max Reauth Req (Integer, String)
      - **dot1x_max_req** (`object`) - Dot1X Max Req (Integer, String)
      - **dot1x_timeout_tx_period** (`object`) - Dot1X Timeout TX Period (Integer, String)
      - **dot1x_timeout_quiet_period** (`object`) - Dot1X Timeout Quiet Period (Integer, String)
      - **dot1x_timeout_supp_timeout** (`object`) - Dot1X Timeout Supp Timeout (Integer, String)
      - **dot1x_timeout_ratelimit_period** (`object`) - Dot1X Timeout Ratelimit Period (Integer, String)
      - **dot1x_timeout_server_timeout** (`object`) - Dot1X Timeout Server Timeout (Integer, String)
      - **mab** (`boolean`) - Mab (Boolean)
      - **mab_eap** (`boolean`) - Mab EAP (Boolean)
      - **access_session_closed** (`boolean`) - Access Session Closed (Boolean)
      - **access_session_monitor** (`boolean`) - Access Session Monitor (Boolean)
      - **access_session_port_control** (`object`) - Access Session Port Control (String, String)
      - **access_session_control_direction** (`object`) - Access Session Control Direction (String, String)
      - **access_session_host_mode** (`object`) - Access Session Host Mode (String, String)
      - **access_session_interface_template_sticky** (`boolean`) - Access Session Interface Template Sticky (Boolean)
      - **access_session_interface_template_sticky_timer** (`object`) - Access Session Interface Template Sticky Timer (Integer, String)
      - **authentication_periodic** (`boolean`) - Authentication Periodic (Boolean)
      - **authentication_timer_reauthenticate_server** (`boolean`) - Authentication Timer Reauthenticate Server (Boolean)
      - **authentication_timer_reauthenticate_range** (`object`) - Authentication Timer Reauthenticate Range (Integer, String)
      - **cts_manual** (`boolean`) - Cts Manual (Boolean)
      - **cts_manual_policy_static_sgt** (`object`) - Cts Manual Policy Static SGT (Integer, String)
      - **cts_manual_policy_static_trusted** (`boolean`) - Cts Manual Policy Static Trusted (Boolean)
      - **cts_manual_propagate_sgt** (`boolean`) - Cts Manual Propagate SGT (Boolean)
      - **cts_role_based_enforcement** (`boolean`) - Cts Role Based Enforcement (Boolean)
  - **udld** (`object`) - Udld (Object)

Elements:
- aggressive
- enable
- message_time
- recovery_interval
    - **aggressive** (`boolean`) - Aggressive (Boolean)
    - **enable** (`boolean`) - Enable (Boolean)
    - **message_time** (`object`) - Message Time (Integer, String)
    - **recovery_interval** (`object`) - Recovery Interval (Integer, String)
  - **vlan** (`object`) - Vlan (Object)

Elements:
- access_maps
- vlans
- filters
- groups
    - **access_maps** (`array`) - Access Maps (List - Object)

Elements:
- name (required)
- sequence (required)
- match_ipv6_addresses
- match_ipv4_addre...
      - **name** (`string`) **(required)** - Name (String)
      - **sequence** (`object`) **(required)** - Sequence (Integer, String)
      - **match_ipv6_addresses** (`object`) - Match IPv6 Addresses (Array, String)
      - **match_ipv4_addresses** (`object`) - Match Ipv4 Addresses (Array, String)
      - **action** (`object`) - Action (String, String)
    - **vlans** (`array`) - Vlans (List - Object)

Elements:
- id (required)
- vni
- access_vfi
- evpn_instance
- evpn_instance_vni
- evpn_instance_...
      - **id** (`object`) **(required)** - ID (Integer, String)
      - **vni** (`object`) - Vni (Integer, String)
      - **access_vfi** (`string`) - Access Vfi (String)
      - **evpn_instance** (`object`) - Evpn Instance (Integer, String)
      - **evpn_instance_vni** (`object`) - Evpn Instance Vni (Integer, String)
      - **evpn_instance_protected** (`boolean`) - Evpn Instance Protected (Boolean)
      - **evpn_instance_profile** (`object`) - Evpn Instance Profile (String, String)
      - **evpn_instance_profile_protected** (`boolean`) - Evpn Instance Profile Protected (Boolean)
      - **remote_span** (`boolean`) - Remote Span (Boolean)
      - **private_vlan_primary** (`boolean`) - Private Vlan Primary (Boolean)
      - **private_vlan_association** (`string`) - Private Vlan Association (String)
      - **private_vlan_community** (`boolean`) - Private Vlan Community (Boolean)
      - **private_vlan_isolated** (`boolean`) - Private Vlan Isolated (Boolean)
      - **name** (`string`) - Name (String)
      - **shutdown** (`boolean`) - Shutdown (Boolean)
    - **filters** (`array`) - Filters (List - Object)

Elements:
- name (required)
- vlan_lists
      - **name** (`string`) **(required)** - Name (String)
      - **vlan_lists** (`object`) - Vlan Lists (Array, String)
    - **groups** (`array`) - Groups (List - Object)

Elements:
- name (required)
- vlan_lists
      - **name** (`string`) **(required)** - Name (String)
      - **vlan_lists** (`object`) - Vlan Lists (Array, String)
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- description
- route_distinguisher
- rd_auto
- address_family_ipv4
- ...
    - **name** (`string`) **(required)** - Name (String)
    - **description** (`string`) - Description (String)
    - **route_distinguisher** (`string`) - Route Distinguisher (String)
    - **rd_auto** (`boolean`) - Rd Auto (Boolean)
    - **address_family_ipv4** (`object`) - Address Family Ipv4 (Object)

Elements:
- enable
- import_route_targets
- import_route_targets_stitching
- export_route_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **import_route_targets** (`array`) - Import Route Targets (List - String)
      - **import_route_targets_stitching** (`array`) - Import Route Targets Stitching (List - String)
      - **export_route_targets** (`array`) - Export Route Targets (List - String)
      - **export_route_targets_stitching** (`array`) - Export Route Targets Stitching (List - String)
      - **route_replicate** (`array`) - Route Replicate (List - Object)

Elements:
- name (required)
- route_map
        - **name** (`object`) **(required)** - Name (String, String)
        - **route_map** (`object`) - Route Map (String, String)
      - **evpn_mcast** (`object`) - Evpn Mcast (Object)

Elements:
- mdt_default_address
- anycast
- data_address
- data_mask_bits
        - **mdt_default_address** (`object`) - Mdt Default Address (String, String)
        - **anycast** (`object`) - Anycast (String, String)
        - **data_address** (`object`) - Data Address (String, String)
        - **data_mask_bits** (`object`) - Data Mask Bits (String, String)
      - **import_map** (`object`) - Import Map (String, String)
      - **export_map** (`object`) - Export Map (String, String)
      - **mdt** (`object`) - Mdt (Object)

Elements:
- default_address
- auto_discovery_vxlan
- auto_discovery_vxlan_inter_as
- auto_discovery_interw...
        - **default_address** (`object`) - Default Address (String, String)
        - **auto_discovery_vxlan** (`boolean`) - Auto Discovery Vxlan (Boolean)
        - **auto_discovery_vxlan_inter_as** (`boolean`) - Auto Discovery Vxlan Inter AS (Boolean)
        - **auto_discovery_interworking_vxlan_pim** (`boolean`) - Auto Discovery Interworking Vxlan Pim (Boolean)
        - **auto_discovery_interworking_vxlan_pim_inter_as** (`boolean`) - Auto Discovery Interworking Vxlan Pim Inter AS (Boolean)
        - **overlay_use_bgp** (`boolean`) - Overlay Use BGP (Boolean)
        - **overlay_use_bgp_spt_only** (`boolean`) - Overlay Use BGP Spt Only (Boolean)
        - **data_multicast** (`array`) - Data Multicast (List - Object)

Elements:
- address (required)
- wildcard (required)
- access_list
          - **address** (`object`) **(required)** - Address (String, String)
          - **wildcard** (`object`) **(required)** - Wildcard (String, String)
          - **access_list** (`object`) - Access List (String, String)
        - **data_threshold** (`object`) - Data Threshold (Integer, String)
    - **address_family_ipv6** (`object`) - Address Family IPv6 (Object)

Elements:
- enable
- import_route_targets
- import_route_targets_stitching
- export_route_...
      - **enable** (`boolean`) - Enable (Boolean)
      - **import_route_targets** (`array`) - Import Route Targets (List - String)
      - **import_route_targets_stitching** (`array`) - Import Route Targets Stitching (List - String)
      - **export_route_targets** (`array`) - Export Route Targets (List - String)
      - **export_route_targets_stitching** (`array`) - Export Route Targets Stitching (List - String)
      - **evpn_mcast** (`object`) - Evpn Mcast (Object)

Elements:
- mdt_default_address
- anycast
- data_address
- data_mask_bits
        - **mdt_default_address** (`object`) - Mdt Default Address (String, String)
        - **anycast** (`object`) - Anycast (String, String)
        - **data_address** (`object`) - Data Address (String, String)
        - **data_mask_bits** (`object`) - Data Mask Bits (String, String)
      - **import_map** (`object`) - Import Map (String, String)
      - **export_map** (`object`) - Export Map (String, String)
    - **vpn_id** (`string`) - VPN ID (String)
      - Pattern: `^[0-9a-fA-F]{1,6}:[0-9a-fA-F]{1,8}$`
    - **vnid** (`array`) - Vnid (List - Object)

Elements:
- vnid_value (required)
- evpn_instance_vni
      - **vnid_value** (`object`) **(required)** - Vnid Value (Integer, String)
      - **evpn_instance_vni** (`array`) - Evpn Instance Vni (List - Object)

Elements:
- vni_num (required)
- core_vlan
        - **vni_num** (`object`) **(required)** - Vni Num (Integer, String)
        - **core_vlan** (`object`) - Core Vlan (Integer, String)
  - **vtp** (`object`) - Vtp (Object)

Elements:
- file
- version
- interface_type
- interface_id
- interface_only
- password
- password_hidden
-...
    - **file** (`string`) - File (String)
    - **version** (`object`) - Version (Integer, String)
    - **interface_type** (`object`) - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **interface_only** (`boolean`) - Interface Only (Boolean)
    - **password** (`string`) - Password (String)
    - **password_hidden** (`boolean`) - Password Hidden (Boolean)
    - **password_secret** (`boolean`) - Password Secret (Boolean)
    - **pruning** (`boolean`) - Pruning (Boolean)
    - **domain** (`string`) - Domain (String)
    - **mode** (`object`) - Mode (String, String)
    - **mode_instance** (`object`) - Mode Instance (String, String)
  - **zone_pair_security** (`array`) - Zone Pair Security (List - Object)

Elements:
- name (required)
- source (required)
- destination (required)
- descripti...
    - **name** (`string`) **(required)** - Name (String)
    - **source** (`string`) **(required)** - Source (String)
    - **destination** (`string`) **(required)** - Destination (String)
    - **description** (`object`) - Description (String, String)
    - **service_policy_type_inspect** (`object`) - Service Policy Type Inspect (String, String)
  - **zone_security** (`object`) - Zone Security (Object)

Elements:
- zones
    - **zones** (`array`) - Zones (List - Object)

Elements:
- name (required)
- description
- protection
- vpns
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **protection** (`string`) - Protection (String)
      - **vpns** (`array`) - Vpns (List - Object)

Elements:
- id (required)
        - **id** (`object`) **(required)** - ID (Integer, String)
- **templates** (`array`) - Templates (List - String)
- **cli_templates** (`array`) - CLI Templates (List - Object)

Elements:
- name (required)
- order
- content (required)
  - **name** (`string`) **(required)** - Name (String)
  - **order** (`integer`) - Order (Integer)
- Maximum value: 9
    - Range: .. - 9
  - **content** (`string`) **(required)** - Content (String)
- **interface_group_policy** (`object`) - Interface Group Policy (String, String)