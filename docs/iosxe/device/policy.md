# IOSXE: policy

Policy (Object)

Elements:
- class_maps
- policy_maps

## Attributes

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