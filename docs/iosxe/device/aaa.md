# IOSXE: aaa

AAA (Object)

Elements:
- new_model
- session_id
- local_authentication_type
- local_authorization
- local_authentication_max_fail_attempts
- radius_dynamic_author
- radius_dynamic_author_clients
- radius_groups
- tacacs_groups
- accounting
- authentication
- authorization
- radius
- tacacs
- usernames

## Attributes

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