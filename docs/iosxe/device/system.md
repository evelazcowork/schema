# IOSXE: system

System (Object)

Elements:
- hostname
- ip_bgp_community_new_format
- ip_routing
- ipv6_unicast_routing
- mtu
- ip_source_route
- ip_domain_lookup
- ip_domain_lookup_nsap
- ip_domain_lookup_recursive
- ip_domain_lookup_vrfs
- ip_domain_name
- login_delay
- login_on_failure
- login_on_failure_log
- login_on_success
- login_on_success_log
- ip_multicast_routing
- multicast_routing_switch
- ip_multicast_routing_distributed
- multicast_routing_vrfs
- ipv6_multicast_routing
- access_session_mac_move_deny
- archive
- boot_system_bootfiles
- boot_system_flash_files
- cisp_enable
- control_plane_service_policy_input
- diagnostic_bootup_level
- enable_secret
- enable_secret_level
- enable_secret_type
- epm_logging
- ip_domain_lookup_source_interface_type
- ip_domain_lookup_source_interface_id
- ip_forward_protocol_nd
- ip_name_servers
- ip_name_servers_vrf
- ip_radius_source_interface_type
- ip_radius_source_interface_id
- ip_radius_source_interface_vrf
- ip_scp_server_enable
- ssh
- ip_tacacs_source_interface_type
- ip_tacacs_source_interface_id
- ip_sla
- ip_tacacs_source_interface_vrf
- memory_free_low_watermark_processor
- pnp_profiles
- redundancy
- redundancy_mode
- transceiver_type_all_monitoring
- http
- ip_hosts
- subscriber_templating
- call_home_contact_email
- call_home_cisco_tac_1_profile_active
- call_home_cisco_tac_1_destination_transport_method
- ip_ftp_passive
- tftp_source_interface_type
- tftp_source_interface_id
- multilink_ppp_bundle_name
- ip_nbar_classification_dns_classify_by_domain
- track_objects
- ip_multicast_route_limit
- ip_domain_list_names
- ip_domain_list_vrf_domain
- ip_domain_list_vrf
- ethernet_cfm_alarm_config_delay
- ethernet_cfm_alarm_config_reset
- standby_redirects
- security_passwords_min_length
- platform
- cef_ipv4_include_ports_source
- cef_ipv4_include_ports_destination
- cef_ipv6_include_ports_source
- cef_ipv6_include_ports_destination
- port_channel_load_balance
- authentication_mac_move_permit
- authentication_mac_move_deny_uncontrolled
- igmp_snooping_querier
- igmp_snooping_querier_version
- igmp_snooping_querier_max_response_time
- igmp_snooping_querier_timer_expiry
- ip_default_gateway
- mac_address_table_aging_time
- device_classifier
- ipv6_mld_snooping
- ipv6_mld_snooping_querier
- table_maps
- power_redundancy_mode_combined
- power_supply_autolc_shutdown
- power_supply_autolc_priority
- switch_provision

## Attributes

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