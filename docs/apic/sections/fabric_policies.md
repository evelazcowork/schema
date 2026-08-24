# APIC: fabric_policies

Fabric Policies (Object)

Elements:
- leaf_switch_profile_name
- leaf_switch_selector_name
- leaf_interface_profile_name
- leaf_interface_selector_name
- leaf_interface_selector_sub_port_name
- spine_switch_profile_name
- spine_switch_selector_name
- spine_interface_profile_name
- spine_interface_selector_name
- spine_interface_selector_sub_port_name
- pod_profile_name
- pod_profile_pod_selector_name
- config_passphrase
- apic_conn_pref
- banners
- ep_loop_protection
- rogue_ep_control
- global_settings
- port_tracking
- remote_leaf_pod_redundancy_policy
- ptp
- ip_aging
- ignore_acked_faults
- use_infra_gipo
- coop_group_policy
- l2_port_mtu
- fabric_isis_redistribute_metric
- fabric_isis_bfd
- fabric_bgp_as
- fabric_bgp_rr
- fabric_bgp_ext_rr
- date_time_format
- dns_policies
- err_disabled_recovery
- pod_policies
- pod_policy_groups
- pod_profiles
- switch_policies
- leaf_switch_policy_groups
- spine_switch_policy_groups
- leaf_interface_policy_groups
- spine_interface_policy_groups
- leaf_switch_profiles
- spine_switch_profiles
- leaf_interface_profiles
- spine_interface_profiles
- external_connectivity_policy
- infra_dscp_translation_policy
- vmware_vmm_domains
- nutanix_vmm_domains
- aaa
- geolocation
- remote_locations
- schedulers
- config_exports
- monitoring
- span
- smart_licensing
- l2_mtu_policies
- system_performance
- interface_policies
- sr_mpls_global_configuration
- atomic_counter
- control_plane_mtu
- macsec_parameters_policies
- macsec_keychain_policies
- macsec_interfaces_policies

## Attributes

- **leaf_switch_profile_name** (`string`) - Leaf Switch Profile Name (String)
- Default value: LEAF\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `LEAF\g<id>` | Length: 1 - 64
- **leaf_switch_selector_name** (`string`) - Leaf Switch Selector Name (String)
- Default value: LEAF\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `LEAF\g<id>` | Length: 1 - 64
- **leaf_interface_profile_name** (`string`) - Leaf Interface Profile Name (String)
- Default value: LEAF\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `LEAF\g<id>` | Length: 1 - 64
- **leaf_interface_selector_name** (`string`) - Leaf Interface Selector Name (String)
- Default value: ETH\g<mod>-\g<port>
- Minimum length: 1
- Maximum length: 64
  - Default: `ETH\g<mod>-\g<port>` | Length: 1 - 64
- **leaf_interface_selector_sub_port_name** (`string`) - Leaf Interface Selector Sub Port Name (String)
- Default value: ETH\g<mod>-\g<port>-\g<sport>
- Minimum length: 1
- Maxi...
  - Default: `ETH\g<mod>-\g<port>-\g<sport>` | Length: 1 - 64
- **spine_switch_profile_name** (`string`) - Spine Switch Profile Name (String)
- Default value: SPINE\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `SPINE\g<id>` | Length: 1 - 64
- **spine_switch_selector_name** (`string`) - Spine Switch Selector Name (String)
- Default value: SPINE\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `SPINE\g<id>` | Length: 1 - 64
- **spine_interface_profile_name** (`string`) - Spine Interface Profile Name (String)
- Default value: SPINE\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `SPINE\g<id>` | Length: 1 - 64
- **spine_interface_selector_name** (`string`) - Spine Interface Selector Name (String)
- Default value: ETH\g<mod>-\g<port>
- Minimum length: 1
- Maximum length: 64
  - Default: `ETH\g<mod>-\g<port>` | Length: 1 - 64
- **spine_interface_selector_sub_port_name** (`string`) - Spine Interface Selector Sub Port Name (String)
- Default value: ETH\g<mod>-\g<port>-\g<sport>
- Minimum length: 1
- Max...
  - Default: `ETH\g<mod>-\g<port>-\g<sport>` | Length: 1 - 64
- **pod_profile_name** (`string`) - Pod Profile Name (String)
- Default value: POD\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `POD\g<id>` | Length: 1 - 64
- **pod_profile_pod_selector_name** (`string`) - Pod Profile Pod Selector Name (String)
- Default value: POD\g<id>
- Minimum length: 1
- Maximum length: 64
  - Default: `POD\g<id>` | Length: 1 - 64
- **config_passphrase** (`string`) - Config Passphrase (String)
- Minimum length: 16
- Maximum length: 32
  - Length: 16 - 32
- **apic_conn_pref** (`string`) - APIC Conn Pref (String)
- Default value: inband
- Allowed values: inband, ooband
  - Allowed: `inband`, `ooband` | Default: `inband`
- **banners** (`object`) - Banners (Object)

Elements:
- apic_gui_alias
- apic_gui_banner_url
- apic_gui_banner_message
- apic_cli_banner
- switch_...
  - **apic_gui_alias** (`string`) - APIC GUI Alias (String)
  - **apic_gui_banner_url** (`string`) - APIC GUI Banner Url (String)
  - **apic_gui_banner_message** (`string`) - APIC GUI Banner Message (String)
  - **apic_cli_banner** (`string`) - APIC CLI Banner (String)
  - **switch_cli_banner** (`string`) - Switch CLI Banner (String)
  - **apic_app_banner** (`string`) - APIC App Banner (String)
  - **apic_app_banner_severity** (`string`) - APIC App Banner Severity (String)
- Default value: info
- Allowed values: critical, info, warning
    - Allowed: `critical`, `info`, `warning` | Default: `info`
  - **escape_html** (`boolean`) - Escape Html (Boolean)
- Default value: true
    - Default: `true`
- **ep_loop_protection** (`object`) - EP Loop Protection (Object)

Elements:
- admin_state
- detection_interval
- detection_multiplier
- action
- bd_learn_dis...
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
    - Default: `false`
  - **detection_interval** (`integer`) - Detection Interval (Integer)
- Default value: 60
- Minimum value: 30
- Maximum value: 300
    - Default: `60` | Range: 30 - 300
  - **detection_multiplier** (`integer`) - Detection Multiplier (Integer)
- Default value: 4
- Minimum value: 1
- Maximum value: 255
    - Default: `4` | Range: 1 - 255
  - **action** (`string`) - Action (String)
- Allowed values: bd-learn-disable, port-disable
    - Allowed: `bd-learn-disable`, `port-disable`
  - **bd_learn_disable** (`boolean`) - Bd Learn Disable (Boolean)
- Default value: true
    - Default: `true`
  - **port_disable** (`boolean`) - Port Disable (Boolean)
- Default value: false
    - Default: `false`
- **rogue_ep_control** (`object`) - Rogue EP Control (Object)

Elements:
- admin_state
- detection_interval
- detection_multiplier
- hold_interval
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
    - Default: `true`
  - **detection_interval** (`integer`) - Detection Interval (Integer)
- Default value: 30
- Minimum value: 30
- Maximum value: 3600
    - Default: `30` | Range: 30 - 3600
  - **detection_multiplier** (`integer`) - Detection Multiplier (Integer)
- Default value: 10
- Minimum value: 2
- Maximum value: 65535
    - Default: `10` | Range: 2 - 65535
  - **hold_interval** (`integer`) - Hold Interval (Integer)
- Default value: 1800
- Minimum value: 300
- Maximum value: 3600
    - Default: `1800` | Range: 300 - 3600
- **global_settings** (`object`) - Global Settings (Object)

Elements:
- domain_validation
- enforce_subnet_check
- opflex_authentication
- disable_remote_...
  - **domain_validation** (`boolean`) - Domain Validation (Boolean)
- Default value: true
    - Default: `true`
  - **enforce_subnet_check** (`boolean`) - Enforce Subnet Check (Boolean)
- Default value: true
    - Default: `true`
  - **opflex_authentication** (`boolean`) - Opflex Authentication (Boolean)
- Default value: false
    - Default: `false`
  - **disable_remote_endpoint_learn** (`boolean`) - Disable Remote Endpoint Learn (Boolean)
- Default value: false
    - Default: `false`
  - **overlapping_vlan_validation** (`boolean`) - Overlapping Vlan Validation (Boolean)
- Default value: true
    - Default: `true`
  - **remote_leaf_direct** (`boolean`) - Remote Leaf Direct (Boolean)
- Default value: true
    - Default: `true`
  - **reallocate_gipo** (`boolean`) - Reallocate Gipo (Boolean)
- Default value: false
    - Default: `false`
- **port_tracking** (`object`) - Port Tracking (Object)

Elements:
- admin_state
- delay
- min_links
- include_apic
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
    - Default: `true`
  - **delay** (`integer`) - Delay (Integer)
- Default value: 120
- Minimum value: 1
- Maximum value: 300
    - Default: `120` | Range: 1 - 300
  - **min_links** (`integer`) - Min Links (Integer)
- Maximum value: 48
    - Range: .. - 48
  - **include_apic** (`boolean`) - Include APIC (Boolean)
- Default value: false
    - Default: `false`
- **remote_leaf_pod_redundancy_policy** (`object`) - Remote Leaf Pod Redundancy Policy (Object)

Elements:
- enable_policy
- preemption
  - **enable_policy** (`boolean`) - Enable Policy (Boolean)
- Default value: false
    - Default: `false`
  - **preemption** (`boolean`) - Preemption (Boolean)
- Default value: false
    - Default: `false`
- **ptp** (`object`) - PTP (Object)

Elements:
- admin_state
- global_domain
- profile
- announce_interval
- announce_timeout
- sync_interval
-...
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
    - Default: `false`
  - **global_domain** (`integer`) - Global Domain (Integer)
- Maximum value: 128
    - Range: .. - 128
  - **profile** (`string`) - Profile (String)
- Default value: aes67
- Allowed values: aes67, default, smpte, telecom_full_path
    - Allowed: `aes67`, `default`, `smpte`, `telecom_full_path` | Default: `aes67`
  - **announce_interval** (`integer`) - Announce Interval (Integer)
- Default value: 1
- Minimum value: -3
- Maximum value: 4
    - Default: `1` | Range: -3 - 4
  - **announce_timeout** (`integer`) - Announce Timeout (Integer)
- Default value: 3
- Minimum value: 2
- Maximum value: 10
    - Default: `3` | Range: 2 - 10
  - **sync_interval** (`integer`) - Sync Interval (Integer)
- Default value: -3
- Minimum value: -7
- Maximum value: 1
    - Default: `-3` | Range: -7 - 1
  - **delay_interval** (`integer`) - Delay Interval (Integer)
- Default value: -2
- Minimum value: -7
- Maximum value: 5
    - Default: `-2` | Range: -7 - 5
- **ip_aging** (`boolean`) - IP Aging (Boolean)
- Default value: true
  - Default: `true`
- **ignore_acked_faults** (`boolean`) - Ignore Acked Faults (Boolean)
- Default value: false
  - Default: `false`
- **use_infra_gipo** (`boolean`) - Use Infra Gipo (Boolean)
- Default value: false
  - Default: `false`
- **coop_group_policy** (`string`) - COOP Group Policy (String)
- Default value: strict
- Allowed values: compatible, strict
  - Allowed: `compatible`, `strict` | Default: `strict`
- **l2_port_mtu** (`integer`) - L2 Port MTU (Integer)
- Default value: 9000
- Minimum value: 576
- Maximum value: 9216
  - Default: `9000` | Range: 576 - 9216
- **fabric_isis_redistribute_metric** (`integer`) - Fabric ISIS Redistribute Metric (Integer)
- Default value: 60
  - Default: `60`
- **fabric_isis_bfd** (`boolean`) - Fabric ISIS BFD (Boolean)
- Default value: true
  - Default: `true`
- **fabric_bgp_as** (`integer`) - Fabric BGP AS (Integer)
- Minimum value: 1
- Maximum value: 4294967295
  - Range: 1 - 4294967295
- **fabric_bgp_rr** (`array`) - Fabric BGP RR (List - Integer)
- **fabric_bgp_ext_rr** (`array`) - Fabric BGP EXT RR (List - Integer)
- **date_time_format** (`object`) - Date Time Format (Object)

Elements:
- display_format
- timezone
- show_offset
  - **display_format** (`string`) - Display Format (String)
- Default value: local
- Allowed values: local, utc
    - Allowed: `local`, `utc` | Default: `local`
  - **timezone** (`string`) - Timezone (String)
- Default value: p0_UTC
    - Default: `p0_UTC`
  - **show_offset** (`boolean`) - Show Offset (Boolean)
- Default value: true
    - Default: `true`
- **dns_policies** (`array`) - DNS Policies (List - Object)

Elements:
- name (required)
- mgmt_epg
- providers
- domains
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
    - Allowed: `inb`, `oob` | Default: `inb`
  - **providers** (`array`) - Providers (List - Object)

Elements:
- ip (required)
- preferred
    - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
    - **preferred** (`boolean`) - Preferred (Boolean)
- Default value: false
      - Default: `false`
  - **domains** (`array`) - Domains (List - Object)

Elements:
- name (required)
- default
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **default** (`boolean`) - Default (Boolean)
- Default value: true
      - Default: `true`
- **err_disabled_recovery** (`object`) - Err Disabled Recovery (Object)

Elements:
- interval
- mcp_loop
- ep_move
- bpdu_guard
  - **interval** (`integer`) - Interval (Integer)
- Default value: 300
- Minimum value: 30
- Maximum value: 65535
    - Default: `300` | Range: 30 - 65535
  - **mcp_loop** (`boolean`) - MCP Loop (Boolean)
- Default value: false
    - Default: `false`
  - **ep_move** (`boolean`) - EP Move (Boolean)
- Default value: false
    - Default: `false`
  - **bpdu_guard** (`boolean`) - BPDU Guard (Boolean)
- Default value: false
    - Default: `false`
- **pod_policies** (`object`) - Pod Policies (Object)

Elements:
- date_time_policies
- snmp_policies
- management_access_policies
  - **date_time_policies** (`array`) - Date Time Policies (List - Object)

Elements:
- name
- ntp_admin_state
- ntp_auth_state
- apic_ntp_server_state
- apic_n...
    - **name** (`string`) - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **ntp_admin_state** (`boolean`) - NTP Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **ntp_auth_state** (`boolean`) - NTP Auth State (Boolean)
- Default value: false
      - Default: `false`
    - **apic_ntp_server_state** (`boolean`) - APIC NTP Server State (Boolean)
- Default value: false
      - Default: `false`
    - **apic_ntp_server_master_mode** (`boolean`) - APIC NTP Server Master Mode (Boolean)
- Default value: false
      - Default: `false`
    - **apic_ntp_server_master_stratum** (`integer`) - APIC NTP Server Master Stratum (Integer)
- Default value: 8
- Minimum value: 1
- Maximum value: 14
      - Default: `8` | Range: 1 - 14
    - **ntp_servers** (`array`) - NTP Servers (List - Object)

Elements:
- hostname_ip (required)
- auth_key_id
- preferred
- mgmt_epg
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **auth_key_id** (`integer`) - Auth Key ID (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
      - **preferred** (`boolean`) - Preferred (Boolean)
- Default value: true
        - Default: `true`
      - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
        - Allowed: `inb`, `oob` | Default: `inb`
    - **ntp_keys** (`array`) - NTP Keys (List - Object)

Elements:
- id (required)
- key (required)
- auth_type (required)
- trusted (required)
      - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
      - **key** (`string`) **(required)** - Key (String)
- Maximum length: 40
        - Length: 0 - 40
      - **auth_type** (`string`) **(required)** - Auth Type (String)
- Allowed values: md5, sha1
        - Allowed: `md5`, `sha1`
      - **trusted** (`boolean`) **(required)** - Trusted (Boolean)
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
      - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
        - Range: .. - 100
      - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
      - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
      - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
  - **snmp_policies** (`array`) - SNMP Policies (List - Object)

Elements:
- name (required)
- admin_state
- location
- contact
- users
- communities
- tr...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **location** (`string`) - Location (String)
- Maximum length: 512
      - Length: 0 - 512
    - **contact** (`string`) - Contact (String)
- Maximum length: 255
      - Length: 0 - 255
    - **users** (`array`) - Users (List - Object)

Elements:
- name (required)
- description
- privacy_type
- privacy_key
- authorization_type
- aut...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **privacy_type** (`string`) - Privacy Type (String)
- Default value: aes-128
- Allowed values: none, des, aes-128
        - Allowed: `none`, `des`, `aes-128` | Default: `aes-128`
      - **privacy_key** (`string`) - Privacy Key (String)
- Minimum length: 8
- Maximum length: 130
        - Length: 8 - 130
      - **authorization_type** (`string`) - Authorization Type (String)
- Default value: hmac-sha1-96
- Allowed values: hmac-md5-96, hmac-sha1-96, hmac-sha2-224, hm...
        - Allowed: `hmac-md5-96`, `hmac-sha1-96`, `hmac-sha2-224`, `hmac-sha2-256`, `hmac-sha2-384`, `hmac-sha2-512` | Default: `hmac-sha1-96`
      - **authorization_key** (`string`) **(required)** - Authorization Key (String)
- Minimum length: 8
- Maximum length: 130
        - Length: 8 - 130
    - **communities** (`array`) - Communities (List - String)
    - **trap_forwarders** (`array`) - Trap Forwarders (List - Object)

Elements:
- ip
- port
      - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
      - **port** (`integer`) - Port (Integer)
- Default value: 162
- Maximum value: 65535
        - Default: `162` | Range: .. - 65535
    - **clients** (`array`) - Clients (List - Object)

Elements:
- name (required)
- description
- mgmt_epg (required)
- entries
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **mgmt_epg** (`string`) **(required)** - MGMT EPG (String)
- Allowed values: inb, oob
        - Allowed: `inb`, `oob`
      - **entries** (`array`) - Entries (List - Object)

Elements:
- name (required)
- ip (required)
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
  - **management_access_policies** (`array`) - Management Access Policies (List - Object)

Elements:
- name (required)
- description
- alias
- ssh
- telnet
- https
- h...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **alias** (`string`) - Alias (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **ssh** (`object`) - SSH (Object)

Elements:
- admin_state
- password_auth
- port
- aes128_ctr
- aes128_gcm
- aes192_ctr
- aes256_ctr
- aes25...
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
        - Default: `true`
      - **password_auth** (`boolean`) - Password Auth (Boolean)
- Default value: true
        - Default: `true`
      - **port** (`integer`) - Port (Integer)
- Default value: 22
- Minimum value: 1
- Maximum value: 65535
        - Default: `22` | Range: 1 - 65535
      - **aes128_ctr** (`boolean`) - Aes128 Ctr (Boolean)
- Default value: true
        - Default: `true`
      - **aes128_gcm** (`boolean`) - Aes128 Gcm (Boolean)
- Default value: true
        - Default: `true`
      - **aes192_ctr** (`boolean`) - Aes192 Ctr (Boolean)
- Default value: true
        - Default: `true`
      - **aes256_ctr** (`boolean`) - Aes256 Ctr (Boolean)
- Default value: true
        - Default: `true`
      - **aes256_gcm** (`boolean`) - Aes256 Gcm (Boolean)
- Default value: true
        - Default: `true`
      - **chacha** (`boolean`) - Chacha (Boolean)
- Default value: false
        - Default: `false`
      - **hmac_sha1** (`boolean`) - Hmac Sha1 (Boolean)
- Default value: false
        - Default: `false`
      - **hmac_sha2_256** (`boolean`) - Hmac Sha2 256 (Boolean)
- Default value: true
        - Default: `true`
      - **hmac_sha2_512** (`boolean`) - Hmac Sha2 512 (Boolean)
- Default value: true
        - Default: `true`
      - **curve25519_sha256** (`boolean`) - Curve25519 Sha256 (Boolean)
- Default value: true
        - Default: `true`
      - **curve25519_sha256_libssh** (`boolean`) - Curve25519 Sha256 Libssh (Boolean)
- Default value: true
        - Default: `true`
      - **dh1_sha1** (`boolean`) - Dh1 Sha1 (Boolean)
- Default value: false
        - Default: `false`
      - **dh14_sha1** (`boolean`) - Dh14 Sha1 (Boolean)
- Default value: false
        - Default: `false`
      - **dh14_sha256** (`boolean`) - Dh14 Sha256 (Boolean)
- Default value: true
        - Default: `true`
      - **dh16_sha512** (`boolean`) - Dh16 Sha512 (Boolean)
- Default value: true
        - Default: `true`
      - **ecdh_sha2_nistp256** (`boolean`) - Ecdh Sha2 Nistp256 (Boolean)
- Default value: true
        - Default: `true`
      - **ecdh_sha2_nistp384** (`boolean`) - Ecdh Sha2 Nistp384 (Boolean)
- Default value: true
        - Default: `true`
      - **ecdh_sha2_nistp521** (`boolean`) - Ecdh Sha2 Nistp521 (Boolean)
- Default value: true
        - Default: `true`
    - **telnet** (`object`) - Telnet (Object)

Elements:
- admin_state
- port
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
        - Default: `false`
      - **port** (`integer`) - Port (Integer)
- Default value: 23
- Minimum value: 1
- Maximum value: 65535
        - Default: `23` | Range: 1 - 65535
    - **https** (`object`) - Https (Object)

Elements:
- admin_state
- client_cert_auth_state
- dh
- port
- tlsv1
- tlsv1_1
- tlsv1_2
- tlsv1_3
- key...
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
        - Default: `true`
      - **client_cert_auth_state** (`boolean`) - Client Cert Auth State (Boolean)
- Default value: false
        - Default: `false`
      - **dh** (`string`) - Dh (String)
- Default value: none
- Allowed values: 1024, 2048, 4096
        - Allowed: `1024`, `2048`, `4096` | Default: `none`
      - **port** (`integer`) - Port (Integer)
- Default value: 443
- Minimum value: 1
- Maximum value: 65535
        - Default: `443` | Range: 1 - 65535
      - **tlsv1** (`boolean`) - Tlsv1 (Boolean)
- Default value: false
        - Default: `false`
      - **tlsv1_1** (`boolean`) - Tlsv1 1 (Boolean)
- Default value: false
        - Default: `false`
      - **tlsv1_2** (`boolean`) - Tlsv1 2 (Boolean)
- Default value: true
        - Default: `true`
      - **tlsv1_3** (`boolean`) - Tlsv1 3 (Boolean)
- Default value: false
        - Default: `false`
      - **key_ring** (`string`) - Key Ring (String)
- Default value: default
        - Default: `default` | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **allow_origins** (`string`) - Allow Origins (String)
        - Pattern: `^[a-zA-Z0-9-_:/.,]{1,256}$`
    - **http** (`object`) - Http (Object)

Elements:
- admin_state
- port
- allow_origins
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
        - Default: `false`
      - **port** (`integer`) - Port (Integer)
- Default value: 80
- Minimum value: 1
- Maximum value: 65535
        - Default: `80` | Range: 1 - 65535
      - **allow_origins** (`string`) - Allow Origins (String)
        - Pattern: `^[a-zA-Z0-9-_:/.,]{1,256}$`
- **pod_policy_groups** (`array`) - Pod Policy Groups (List - Object)

Elements:
- name (required)
- description
- snmp_policy
- date_time_policy
- manageme...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **snmp_policy** (`string`) - SNMP Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **date_time_policy** (`string`) - Date Time Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **management_access_policy** (`string`) - Management Access Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **bgp_route_reflector_policy** (`string`) - BGP Route Reflector Policy (String)
- Default value: default
    - Default: `default` | Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **pod_profiles** (`array`) - Pod Profiles (List - Object)

Elements:
- name (required)
- selectors
- expected_state
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- policy
- type
- pod_blocks
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **policy** (`string`) - Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **type** (`string`) - Type (String)
- Default value: range
- Allowed values: all, range
      - Allowed: `all`, `range` | Default: `range`
    - **pod_blocks** (`array`) - Pod Blocks (List - Object)

Elements:
- name (required)
- from (required)
- to
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
      - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 255
        - Range: 1 - 255
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **switch_policies** (`object`) - Switch Policies (Object)

Elements:
- psu_policies
- node_control_policies
  - **psu_policies** (`array`) - PSU Policies (List - Object)

Elements:
- name (required)
- admin_state (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **admin_state** (`string`) **(required)** - Admin State (String)
- Allowed values: combined, nnred, n1red
      - Allowed: `combined`, `nnred`, `n1red`
  - **node_control_policies** (`array`) - Node Control Policies (List - Object)

Elements:
- name (required)
- dom
- telemetry
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **dom** (`boolean`) - DOM (Boolean)
- Default value: true
      - Default: `true`
    - **telemetry** (`string`) - Telemetry (String)
- Default value: telemetry
- Allowed values: netflow, telemetry, analytics
      - Allowed: `netflow`, `telemetry`, `analytics` | Default: `telemetry`
- **leaf_switch_policy_groups** (`array`) - Leaf Switch Policy Groups (List - Object)

Elements:
- name (required)
- psu_policy
- node_control_policy
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **psu_policy** (`string`) - PSU Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **node_control_policy** (`string`) - Node Control Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **spine_switch_policy_groups** (`array`) - Spine Switch Policy Groups (List - Object)

Elements:
- name (required)
- psu_policy
- node_control_policy
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **psu_policy** (`string`) - PSU Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **node_control_policy** (`string`) - Node Control Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **leaf_interface_policy_groups** (`array`) - Leaf Interface Policy Groups (List - Object)

Elements:
- name (required)
- description
- link_level_policy
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **link_level_policy** (`string`) - Link Level Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **spine_interface_policy_groups** (`array`) - Spine Interface Policy Groups (List - Object)

Elements:
- name (required)
- description
- link_level_policy
- macsec_po...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **link_level_policy** (`string`) - Link Level Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **macsec_policy** (`string`) - Macsec Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
- **leaf_switch_profiles** (`array`) - Leaf Switch Profiles (List - Object)

Elements:
- name (required)
- selectors
- interface_profiles
- expected_state
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- policy
- node_blocks
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **policy** (`string`) - Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **node_blocks** (`array`) - Node Blocks (List - Object)

Elements:
- name (required)
- from (required)
- to
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 4000
        - Range: 1 - 4000
      - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 4000
        - Range: 1 - 4000
  - **interface_profiles** (`array`) - Interface Profiles (List - String)
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **spine_switch_profiles** (`array`) - Spine Switch Profiles (List - Object)

Elements:
- name (required)
- selectors
- interface_profiles
- expected_state
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- policy
- node_blocks
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **policy** (`string`) - Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **node_blocks** (`array`) - Node Blocks (List - Object)

Elements:
- name (required)
- from (required)
- to
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 4000
        - Range: 1 - 4000
      - **to** (`integer`) - To (Integer)
- Minimum value: 1
- Maximum value: 4000
        - Range: 1 - 4000
  - **interface_profiles** (`array`) - Interface Profiles (List - String)
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **leaf_interface_profiles** (`array`) - Leaf Interface Profiles (List - Object)

Elements:
- name (required)
- selectors
- expected_state
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- description
- policy_group
- port_blocks
- sub_port_blocks
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **policy_group** (`string`) - Policy Group (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **port_blocks** (`array`) - Port Blocks (List - Object)

Elements:
- name (required)
- description
- from_module
- from_port (required)
- to_module
...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **from_module** (`integer`) - From Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **from_port** (`integer`) **(required)** - From Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **to_module** (`integer`) - To Module (Integer)
- Minimum value: 1
- Maximum value: 9
        - Range: 1 - 9
      - **to_port** (`integer`) - To Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
    - **sub_port_blocks** (`array`) - Sub Port Blocks (List - Object)

Elements:
- name (required)
- description
- from_module
- from_port (required)
- to_mod...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **from_module** (`integer`) - From Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **from_port** (`integer`) **(required)** - From Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **to_module** (`integer`) - To Module (Integer)
- Minimum value: 1
- Maximum value: 9
        - Range: 1 - 9
      - **to_port** (`integer`) - To Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **from_sub_port** (`integer`) **(required)** - From Sub Port (Integer)
- Minimum value: 1
- Maximum value: 16
        - Range: 1 - 16
      - **to_sub_port** (`integer`) - To Sub Port (Integer)
- Minimum value: 1
- Maximum value: 16
        - Range: 1 - 16
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **spine_interface_profiles** (`array`) - Spine Interface Profiles (List - Object)

Elements:
- name (required)
- selectors
- expected_state
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **selectors** (`array`) - Selectors (List - Object)

Elements:
- name (required)
- description
- policy_group
- port_blocks
- sub_port_blocks
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.,:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **policy_group** (`string`) - Policy Group (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **port_blocks** (`array`) - Port Blocks (List - Object)

Elements:
- name (required)
- description
- from_module
- from_port (required)
- to_module
...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **from_module** (`integer`) - From Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **from_port** (`integer`) **(required)** - From Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **to_module** (`integer`) - To Module (Integer)
- Minimum value: 1
- Maximum value: 9
        - Range: 1 - 9
      - **to_port** (`integer`) - To Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
    - **sub_port_blocks** (`array`) - Sub Port Blocks (List - Object)

Elements:
- name (required)
- description
- from_module
- from_port (required)
- to_mod...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **from_module** (`integer`) - From Module (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 9
        - Default: `1` | Range: 1 - 9
      - **from_port** (`integer`) **(required)** - From Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **to_module** (`integer`) - To Module (Integer)
- Minimum value: 1
- Maximum value: 9
        - Range: 1 - 9
      - **to_port** (`integer`) - To Port (Integer)
- Minimum value: 1
- Maximum value: 127
        - Range: 1 - 127
      - **from_sub_port** (`integer`) **(required)** - From Sub Port (Integer)
- Minimum value: 1
- Maximum value: 16
        - Range: 1 - 16
      - **to_sub_port** (`integer`) - To Sub Port (Integer)
- Minimum value: 1
- Maximum value: 16
        - Range: 1 - 16
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **external_connectivity_policy** (`object`) - External Connectivity Policy (Object)

Elements:
- name (required)
- fabric_id
- site_id
- peering_type
- bgp_password
-...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **fabric_id** (`integer`) - Fabric ID (Integer)
- Default value: 1
- Maximum value: 1000
    - Default: `1` | Range: .. - 1000
  - **site_id** (`integer`) - Site ID (Integer)
- Default value: 1
- Maximum value: 1000
    - Default: `1` | Range: .. - 1000
  - **peering_type** (`string`) - Peering Type (String)
- Default value: full_mesh
- Allowed values: full_mesh, route_reflector
    - Allowed: `full_mesh`, `route_reflector` | Default: `full_mesh`
  - **bgp_password** (`string`) - BGP Password (String)
  - **route_target** (`string`) - Route Target (String)
- Default value: extended:as2-nn4:5:16
    - Default: `extended:as2-nn4:5:16`
  - **routing_profiles** (`array`) - Routing Profiles (List - Object)

Elements:
- name (required)
- description
- subnets
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **subnets** (`array`) - Subnets (List - String)
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **infra_dscp_translation_policy** (`object`) - Infra DSCP Translation Policy (Object)

Elements:
- admin_state
- control_plane
- policy_plane
- span
- traceroute
- lev...
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
    - Default: `false`
  - **control_plane** (`object`) - Control Plane (String, Integer)
- Default value: CS7
    - Default: `CS7`
  - **policy_plane** (`object`) - Policy Plane (String, Integer)
- Default value: CS4
    - Default: `CS4`
  - **span** (`object`) - Span (String, Integer)
- Default value: CS1
    - Default: `CS1`
  - **traceroute** (`object`) - Traceroute (String, Integer)
- Default value: CS2
    - Default: `CS2`
  - **level_1** (`object`) - Level 1 (String, Integer)
- Default value: EF
    - Default: `EF`
  - **level_2** (`object`) - Level 2 (String, Integer)
- Default value: CS3
    - Default: `CS3`
  - **level_3** (`object`) - Level 3 (String, Integer)
- Default value: CS0
    - Default: `CS0`
  - **level_4** (`object`) - Level 4 (String, Integer)
- Default value: AF11
    - Default: `AF11`
  - **level_5** (`object`) - Level 5 (String, Integer)
- Default value: AF21
    - Default: `AF21`
  - **level_6** (`object`) - Level 6 (String, Integer)
- Default value: AF31
    - Default: `AF31`
- **vmware_vmm_domains** (`array`) - Vmware VMM Domains (List - Object)

Elements:
- name (required)
- access_mode
- delimiter
- tag_collection
- vlan_pool
-...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **access_mode** (`string`) - Access Mode (String)
- Default value: read-write
- Allowed values: read-only, read-write
    - Allowed: `read-only`, `read-write` | Default: `read-write`
  - **delimiter** (`string`) - Delimiter (String)
    - Pattern: `^[|~!@^+=]$`
  - **tag_collection** (`boolean`) - Tag Collection (Boolean)
- Default value: false
    - Default: `false`
  - **vlan_pool** (`string`) - Vlan Pool (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **allocation** (`string`) - Allocation (String)
- Default value: dynamic
- Allowed values: dynamic, static
    - Allowed: `dynamic`, `static` | Default: `dynamic`
  - **security_domains** (`array`) - Security Domains (List - String)
  - **vswitch** (`object`) - vSwitch (Object)

Elements:
- cdp_policy
- lldp_policy
- port_channel_policy
- enhanced_lags
- mtu_policy
- netflow_expo...
    - **cdp_policy** (`string`) - CDP Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **lldp_policy** (`string`) - LLDP Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **port_channel_policy** (`string`) - Port Channel Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **enhanced_lags** (`array`) - Enhanced Lags (List - Object)

Elements:
- name (required)
- mode
- lb_mode
- num_links
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,16}$`
      - **mode** (`string`) - Mode (String)
- Default value: active
- Allowed values: active, passive
        - Allowed: `active`, `passive` | Default: `active`
      - **lb_mode** (`string`) - Lb Mode (String)
- Default value: src-dst-ip
- Allowed values: dst-ip, dst-ip-l4port, dst-ip-vlan, dst-ip-l4port-vlan, d...
        - Allowed: `dst-ip`, `dst-ip-l4port`, `dst-ip-vlan`, `dst-ip-l4port-vlan`, `dst-mac`, `dst-l4port`, `src-ip`, `src-ip-l4port`, `src-ip-vlan`, `src-ip-l4port-vlan`, `src-mac`, `src-l4port`, `src-dst-ip`, `src-dst-ip-l4port`, `src-dst-ip-vlan`, `... +5 more` | Default: `src-dst-ip`
      - **num_links** (`integer`) - Num Links (Integer)
- Default value: 2
- Minimum value: 2
- Maximum value: 8
        - Default: `2` | Range: 2 - 8
    - **mtu_policy** (`string`) - MTU Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **netflow_exporter_policy** (`string`) - Netflow Exporter Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **credential_policies** (`array`) - Credential Policies (List - Object)

Elements:
- name (required)
- username (required)
- password (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **username** (`string`) **(required)** - Username (String)
      - Pattern: `[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **password** (`string`) **(required)** - Password (String)
  - **vcenters** (`array`) - vCenters (List - Object)

Elements:
- name (required)
- hostname_ip (required)
- datacenter (required)
- dvs_version
- s...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
    - **datacenter** (`string`) **(required)** - Datacenter (String)
- Minimum length: 1
- Maximum length: 512
      - Length: 1 - 512
    - **dvs_version** (`string`) - DVS Version (String)
- Default value: unmanaged
      - Default: `unmanaged` | Pattern: `^(unmanaged|\d+\.\d+)$`
    - **statistics** (`boolean`) - Statistics (Boolean)
- Default value: false
      - Default: `false`
    - **credential_policy** (`string`) **(required)** - Credential Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
      - Allowed: `inb`, `oob` | Default: `inb`
  - **uplinks** (`array`) - Uplinks (List - Object)

Elements:
- id (required)
- name (required)
    - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 32
      - Range: 1 - 32
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **trunk_port_groups** (`array`) - Trunk Port Groups (List - Object)

Elements:
- name (required)
- promiscuous_mode
- immediacy
- mac_change
- forged_tran...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **promiscuous_mode** (`boolean`) - Promiscuous Mode (Boolean)
- Default value: false
      - Default: `false`
    - **immediacy** (`string`) - Immediacy (String)
- Default value: lazy
- Allowed values: immediate, lazy
      - Allowed: `immediate`, `lazy` | Default: `lazy`
    - **mac_change** (`boolean`) - MAC Change (Boolean)
- Default value: false
      - Default: `false`
    - **forged_transmit** (`boolean`) - Forged Transmit (Boolean)
- Default value: false
      - Default: `false`
    - **enhanced_lag_policy** (`string`) - Enhanced Lag Policy (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,16}$`
    - **vlan_ranges** (`array`) - Vlan Ranges (List - Object)

Elements:
- from (required)
- to (required)
      - **from** (`integer`) **(required)** - From (Integer)
- Minimum value: 1
- Maximum value: 4094
        - Range: 1 - 4094
      - **to** (`integer`) **(required)** - To (Integer)
- Minimum value: 1
- Maximum value: 4094
        - Range: 1 - 4094
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **nutanix_vmm_domains** (`array`) - Nutanix VMM Domains (List - Object)

Elements:
- name (required)
- access_mode
- vlan_pool
- allocation
- custom_vswitch...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **access_mode** (`string`) - Access Mode (String)
- Default value: read-write
- Allowed values: read-only, read-write
    - Allowed: `read-only`, `read-write` | Default: `read-write`
  - **vlan_pool** (`string`) - Vlan Pool (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **allocation** (`string`) - Allocation (String)
- Default value: dynamic
- Allowed values: dynamic, static
    - Allowed: `dynamic`, `static` | Default: `dynamic`
  - **custom_vswitch_name** (`string`) - Custom vSwitch Name (String)
- Maximum length: 512
    - Length: 0 - 512
  - **controller_profile** (`object`) - Controller Profile (Object)

Elements:
- name (required)
- hostname_ip (required)
- datacenter (required)
- aos_version
...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
    - **datacenter** (`string`) **(required)** - Datacenter (String)
- Minimum length: 1
- Maximum length: 512
      - Length: 1 - 512
    - **aos_version** (`string`) - Aos Version (String)
- Default value: unknown
- Allowed values: unknown, 6.5, 6.6
      - Allowed: `unknown`, `6.5`, `6.6` | Default: `unknown`
    - **credentials** (`string`) **(required)** - Credentials (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **statistics** (`boolean`) - Statistics (Boolean)
- Default value: false
      - Default: `false`
    - **cluster_controller** (`object`) - Cluster Controller (Object)

Elements:
- name (required)
- hostname_ip (required)
- cluster_name (required)
- credential...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **cluster_name** (`string`) **(required)** - Cluster Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **credentials** (`string`) **(required)** - Credentials (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
        - Range: .. - 65535
  - **security_domains** (`array`) - Security Domains (List - String)
  - **credential_policies** (`array`) - Credential Policies (List - Object)

Elements:
- name (required)
- username (required)
- password (required)
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **username** (`string`) **(required)** - Username (String)
      - Pattern: `[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **password** (`string`) **(required)** - Password (String)
- **aaa** (`object`) - AAA (Object)

Elements:
- remote_user_login_policy
- default_fallback_check
- default_realm
- default_login_domain
- con...
  - **remote_user_login_policy** (`string`) - Remote User Login Policy (String)
- Default value: no-login
- Allowed values: assign-default-role, no-login
    - Allowed: `assign-default-role`, `no-login` | Default: `no-login`
  - **default_fallback_check** (`boolean`) - Default Fallback Check (Boolean)
- Default value: false
    - Default: `false`
  - **default_realm** (`string`) - Default Realm (String)
- Default value: local
- Allowed values: local, tacacs, ldap, radius
    - Allowed: `local`, `tacacs`, `ldap`, `radius` | Default: `local`
  - **default_login_domain** (`string`) - Default Login Domain (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **console_realm** (`string`) - Console Realm (String)
- Default value: local
- Allowed values: local, tacacs, ldap, radius
    - Allowed: `local`, `tacacs`, `ldap`, `radius` | Default: `local`
  - **console_login_domain** (`string`) - Console Login Domain (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **management_settings** (`object`) - Management Settings (Object)

Elements:
- password_strength_check
- password_strength_profile
- password_change_during_i...
    - **password_strength_check** (`boolean`) - Password Strength Check (Boolean)
- Default value: false
      - Default: `false`
    - **password_strength_profile** (`object`) - Password Strength Profile (Object)

Elements:
- password_mininum_length
- password_maximum_length
- password_strength_te...
      - **password_mininum_length** (`integer`) - Password Mininum Length (Integer)
- Default value: 8
- Minimum value: 8
- Maximum value: 64
        - Default: `8` | Range: 8 - 64
      - **password_maximum_length** (`integer`) - Password Maximum Length (Integer)
- Default value: 64
- Minimum value: 8
- Maximum value: 64
        - Default: `64` | Range: 8 - 64
      - **password_strength_test_type** (`string`) - Password Strength Test Type (String)
- Default value: default
- Allowed values: default, custom
        - Allowed: `default`, `custom` | Default: `default`
      - **password_class_flags** (`array`) - Password Class Flags (List - String)
    - **password_change_during_interval** (`boolean`) - Password Change During Interval (Boolean)
- Default value: true
      - Default: `true`
    - **password_change_count** (`integer`) - Password Change Count (Integer)
- Default value: 2
- Maximum value: 10
      - Default: `2` | Range: .. - 10
    - **password_change_interval** (`integer`) - Password Change Interval (Integer)
- Default value: 48
- Maximum value: 745
      - Default: `48` | Range: .. - 745
    - **password_no_change_interval** (`integer`) - Password No Change Interval (Integer)
- Default value: 24
- Maximum value: 745
      - Default: `24` | Range: .. - 745
    - **password_history_count** (`integer`) - Password History Count (Integer)
- Default value: 5
- Maximum value: 15
      - Default: `5` | Range: .. - 15
    - **web_token_timeout** (`integer`) - Web Token Timeout (Integer)
- Default value: 600
- Minimum value: 300
- Maximum value: 9600
      - Default: `600` | Range: 300 - 9600
    - **web_token_max_validity** (`integer`) - Web Token Max Validity (Integer)
- Default value: 24
- Minimum value: 4
- Maximum value: 24
      - Default: `24` | Range: 4 - 24
    - **web_session_idle_timeout** (`integer`) - Web Session Idle Timeout (Integer)
- Default value: 1200
- Minimum value: 60
- Maximum value: 65525
      - Default: `1200` | Range: 60 - 65525
    - **include_refresh_session_records** (`boolean`) - Include Refresh Session Records (Boolean)
- Default value: true
      - Default: `true`
    - **enable_login_block** (`boolean`) - Enable Login Block (Boolean)
- Default value: false
      - Default: `false`
    - **login_block_duration** (`integer`) - Login Block Duration (Integer)
- Default value: 60
- Minimum value: 1
- Maximum value: 1440
      - Default: `60` | Range: 1 - 1440
    - **login_max_failed_attempts** (`integer`) - Login Max Failed Attempts (Integer)
- Default value: 5
- Minimum value: 1
- Maximum value: 15
      - Default: `5` | Range: 1 - 15
    - **login_max_failed_attempts_window** (`integer`) - Login Max Failed Attempts Window (Integer)
- Default value: 5
- Minimum value: 1
- Maximum value: 720
      - Default: `5` | Range: 1 - 720
  - **tacacs_providers** (`array`) - Tacacs Providers (List - Object)

Elements:
- hostname_ip (required)
- description
- port
- protocol
- key
- timeout
- r...
    - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **port** (`integer`) - Port (Integer)
- Default value: 49
- Maximum value: 65535
      - Default: `49` | Range: .. - 65535
    - **protocol** (`string`) - Protocol (String)
- Default value: pap
- Allowed values: pap, chap, mschap
      - Allowed: `pap`, `chap`, `mschap` | Default: `pap`
    - **key** (`string`) - Key (String)
    - **timeout** (`integer`) - Timeout (Integer)
- Default value: 5
- Maximum value: 60
      - Default: `5` | Range: .. - 60
    - **retries** (`integer`) - Retries (Integer)
- Maximum value: 5
      - Range: .. - 5
    - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
      - Allowed: `inb`, `oob` | Default: `inb`
    - **monitoring** (`boolean`) - Monitoring (Boolean)
- Default value: false
      - Default: `false`
    - **monitoring_username** (`string`) - Monitoring Username (String)
      - Pattern: `^[a-zA-Z0-9][a-zA-Z0-9_.@-]{0,31}$`
    - **monitoring_password** (`string`) - Monitoring Password (String)
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
      - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
        - Range: .. - 100
      - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
      - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
      - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
  - **radius_providers** (`array`) - Radius Providers (List - Object)

Elements:
- hostname_ip (required)
- description
- port
- protocol
- key
- timeout
- r...
    - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **port** (`integer`) - Port (Integer)
- Default value: 1812
- Maximum value: 65535
      - Default: `1812` | Range: .. - 65535
    - **protocol** (`string`) - Protocol (String)
- Default value: pap
- Allowed values: pap, chap, mschap
      - Allowed: `pap`, `chap`, `mschap` | Default: `pap`
    - **key** (`string`) - Key (String)
    - **timeout** (`integer`) - Timeout (Integer)
- Default value: 5
- Maximum value: 60
      - Default: `5` | Range: .. - 60
    - **retries** (`integer`) - Retries (Integer)
- Maximum value: 5
      - Range: .. - 5
    - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
      - Allowed: `inb`, `oob` | Default: `inb`
    - **monitoring** (`boolean`) - Monitoring (Boolean)
- Default value: false
      - Default: `false`
    - **monitoring_username** (`string`) - Monitoring Username (String)
      - Pattern: `^[a-zA-Z0-9][a-zA-Z0-9_.@-]{0,31}$`
    - **monitoring_password** (`string`) - Monitoring Password (String)
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
      - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
        - Range: .. - 100
      - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
      - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
      - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
  - **users** (`array`) - Users (List - Object)

Elements:
- username (required)
- password (required)
- first_name
- last_name
- phone
- email
- ...
    - **username** (`string`) **(required)** - Username (String)
      - Pattern: `^[a-zA-Z0-9_.-]{1,31}$`
    - **password** (`string`) **(required)** - Password (String)
- Minimum length: 1
- Maximum length: 256
      - Length: 1 - 256
    - **first_name** (`string`) - First Name (String)
- Minimum length: 1
- Maximum length: 32
      - Length: 1 - 32
    - **last_name** (`string`) - Last Name (String)
- Minimum length: 1
- Maximum length: 32
      - Length: 1 - 32
    - **phone** (`string`) - Phone (String)
- Minimum length: 1
- Maximum length: 16
      - Length: 1 - 16
    - **email** (`string`) - Email (String)
      - Pattern: `^(?!.{64,})[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+$`
    - **certificate_name** (`string`) - Certificate Name (String)
- Minimum length: 1
- Maximum length: 128
      - Length: 1 - 128
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **status** (`string`) - Status (String)
- Default value: active
- Allowed values: active, inactive, blocked
      - Allowed: `active`, `inactive`, `blocked` | Default: `active`
    - **expires** (`boolean`) - Expires (Boolean)
- Default value: false
      - Default: `false`
    - **expire_date** (`object`) - Expire Date (String, String)
    - **domains** (`array`) - Domains (List - Object)

Elements:
- name (required)
- roles
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **roles** (`array`) - Roles (List - Object)

Elements:
- name (required)
- privilege_type
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.-]{1,31}$`
        - **privilege_type** (`string`) - Privilege Type (String)
- Default value: write
- Allowed values: write, read
          - Allowed: `write`, `read` | Default: `write`
    - **certificates** (`array`) - Certificates (List - Object)

Elements:
- name (required)
- data (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **data** (`string`) **(required)** - Data (String)
    - **ssh_keys** (`array`) - SSH Keys (List - Object)

Elements:
- name (required)
- data (required)
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **data** (`string`) **(required)** - Data (String)
        - Pattern: `^[a-zA-Z0-9=
/+ _.@-]{1,16384}$`
  - **login_domains** (`array`) - Login Domains (List - Object)

Elements:
- name (required)
- realm (required)
- description
- auth_choice
- ldap_group_m...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **realm** (`string`) **(required)** - Realm (String)
- Allowed values: local, tacacs, ldap, radius
      - Allowed: `local`, `tacacs`, `ldap`, `radius`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **auth_choice** (`string`) - Auth Choice (String)
- Default value: CiscoAVPair
- Allowed values: CiscoAVPair, LdapGroupMap
      - Allowed: `CiscoAVPair`, `LdapGroupMap` | Default: `CiscoAVPair`
    - **ldap_group_map** (`string`) - Ldap Group Map (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,31}$`
    - **tacacs_providers** (`array`) - Tacacs Providers (List - Object)

Elements:
- hostname_ip (required)
- priority
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **priority** (`integer`) - Priority (Integer)
- Maximum value: 16
        - Range: .. - 16
    - **ldap_providers** (`array`) - Ldap Providers (List - Object)

Elements:
- hostname_ip (required)
- priority
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **priority** (`integer`) - Priority (Integer)
- Maximum value: 16
        - Range: .. - 16
    - **radius_providers** (`array`) - Radius Providers (List - Object)

Elements:
- hostname_ip (required)
- priority
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **priority** (`integer`) - Priority (Integer)
- Maximum value: 16
        - Range: .. - 16
  - **ca_certificates** (`array`) - CA Certificates (List - Object)

Elements:
- name (required)
- description
- certificate_chain
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **certificate_chain** (`string`) - Certificate Chain (String)
      - Pattern: `^[a-zA-Z0-9=
/+ _.@-]{1,16384}$`
  - **key_rings** (`array`) - Key Rings (List - Object)

Elements:
- name (required)
- description
- certificate
- modulus
- ca_certificate
- private_...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **certificate** (`string`) - Certificate (String)
      - Pattern: `^[a-zA-Z0-9=
/+ _.@-]{1,16384}$`
    - **modulus** (`string`) - Modulus (String)
- Default value: mod2048
- Allowed values: mod512, mod1024, mod1536, mod2048, mod3072, mod4096
      - Allowed: `mod512`, `mod1024`, `mod1536`, `mod2048`, `mod3072`, `mod4096` | Default: `mod2048`
    - **ca_certificate** (`string`) - CA Certificate (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **private_key** (`string`) - Private Key (String)
      - Pattern: `^[a-zA-Z0-9=
/+ _.@-]{1,16384}$`
  - **ldap** (`object`) - Ldap (Object)

Elements:
- providers
- group_map_rules
- group_maps
    - **providers** (`array`) - Providers (List - Object)

Elements:
- hostname_ip (required)
- description
- port
- bind_dn
- base_dn
- password
- time...
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **port** (`integer`) - Port (Integer)
- Default value: 389
- Maximum value: 65535
        - Default: `389` | Range: .. - 65535
      - **bind_dn** (`string`) - Bind Dn (String)
      - **base_dn** (`string`) - Base Dn (String)
      - **password** (`string`) - Password (String)
      - **timeout** (`integer`) - Timeout (Integer)
- Default value: 30
- Minimum value: 5
- Maximum value: 60
        - Default: `30` | Range: 5 - 60
      - **retries** (`integer`) - Retries (Integer)
- Maximum value: 5
        - Range: .. - 5
      - **enable_ssl** (`boolean`) - Enable Ssl (Boolean)
- Default value: false
        - Default: `false`
      - **filter** (`string`) - Filter (String)
      - **attribute** (`string`) - Attribute (String)
      - **ssl_validation_level** (`string`) - Ssl Validation Level (String)
- Default value: strict
- Allowed values: permissive, strict
        - Allowed: `permissive`, `strict` | Default: `strict`
      - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
        - Allowed: `inb`, `oob` | Default: `inb`
      - **server_monitoring** (`boolean`) - Server Monitoring (Boolean)
- Default value: false
        - Default: `false`
      - **monitoring_username** (`string`) - Monitoring Username (String)
- Default value: default
        - Default: `default` | Pattern: `^[a-zA-Z0-9][a-zA-Z0-9_.@-]{0,31}$`
      - **monitoring_password** (`string`) - Monitoring Password (String)
      - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
        - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
          - Range: .. - 100
        - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
        - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
        - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
    - **group_map_rules** (`array`) - Group Map Rules (List - Object)

Elements:
- name (required)
- description
- group_dn
- security_domains
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **group_dn** (`string`) - Group Dn (String)
      - **security_domains** (`array`) - Security Domains (List - Object)

Elements:
- name (required)
- roles
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,31}$`
        - **roles** (`array`) - Roles (List - Object)

Elements:
- name (required)
- privilege_type
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.-]{1,31}$`
          - **privilege_type** (`string`) - Privilege Type (String)
- Default value: write
- Allowed values: write, read
            - Allowed: `write`, `read` | Default: `write`
    - **group_maps** (`array`) - Group Maps (List - Object)

Elements:
- name (required)
- rules
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **rules** (`array`) - Rules (List - Object)

Elements:
- name (required)
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **security_domains** (`array`) - Security Domains (List - Object)

Elements:
- name (required)
- description
- restricted_rbac_domain
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **restricted_rbac_domain** (`boolean`) - Restricted Rbac Domain (Boolean)
- Default value: false
      - Default: `false`
- **geolocation** (`object`) - Geolocation (Object)

Elements:
- sites
  - **sites** (`array`) - Sites (List - Object)

Elements:
- name (required)
- description
- buildings
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **buildings** (`array`) - Buildings (List - Object)

Elements:
- name (required)
- description
- floors
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **floors** (`array`) - Floors (List - Object)

Elements:
- name (required)
- description
- rooms
        - **name** (`string`) **(required)** - Name (String)
          - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
        - **description** (`string`) - Description (String)
          - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
        - **rooms** (`array`) - Rooms (List - Object)

Elements:
- name (required)
- description
- rows
          - **name** (`string`) **(required)** - Name (String)
            - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
          - **description** (`string`) - Description (String)
            - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
          - **rows** (`array`) - Rows (List - Object)

Elements:
- name (required)
- description
- racks
            - **name** (`string`) **(required)** - Name (String)
              - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
            - **description** (`string`) - Description (String)
              - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
            - **racks** (`array`) - Racks (List - Object)

Elements:
- name (required)
- description
- nodes
- **remote_locations** (`array`) - Remote Locations (List - Object)

Elements:
- name (required)
- description
- hostname_ip (required)
- protocol (require...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
  - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: ftp, sftp, scp
    - Allowed: `ftp`, `sftp`, `scp`
  - **path** (`string`) - Path (String)
- Default value: /
- Maximum length: 512
    - Default: `/` | Length: 0 - 512
  - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
    - Range: .. - 65535
  - **auth_type** (`string`) - Auth Type (String)
- Default value: password
- Allowed values: password, ssh_keys
    - Allowed: `password`, `ssh_keys` | Default: `password`
  - **username** (`string`) **(required)** - Username (String)
    - Pattern: `^[a-zA-Z0-9][a-zA-Z0-9_.@\\-]{0,31}$`
  - **password** (`string`) - Password (String)
  - **ssh_public_key** (`string`) - SSH Public Key (String)
  - **ssh_private_key** (`string`) - SSH Private Key (String)
  - **ssh_passphrase** (`string`) - SSH Passphrase (String)
- Minimum length: 1
- Maximum length: 512
    - Length: 1 - 512
  - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
    - Allowed: `inb`, `oob` | Default: `inb`
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **schedulers** (`array`) - Schedulers (List - Object)

Elements:
- name (required)
- description
- recurring_windows
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **recurring_windows** (`array`) - Recurring Windows (List - Object)

Elements:
- name (required)
- day
- hour
- minute
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **day** (`string`) - Day (String)
- Default value: every-day
- Allowed values: every-day, odd-day, even-day, Monday, Tuesday, Wednesday, Thur...
      - Allowed: `every-day`, `odd-day`, `even-day`, `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`, `Sunday` | Default: `every-day`
    - **hour** (`integer`) - Hour (Integer)
- Maximum value: 23
      - Range: .. - 23
    - **minute** (`integer`) - Minute (Integer)
- Maximum value: 59
      - Range: .. - 59
- **config_exports** (`array`) - Config Exports (List - Object)

Elements:
- name (required)
- description
- format
- remote_location
- scheduler
- snaps...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **format** (`string`) - Format (String)
- Default value: json
- Allowed values: json, xml
    - Allowed: `json`, `xml` | Default: `json`
  - **remote_location** (`string`) - Remote Location (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **scheduler** (`string`) - Scheduler (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **snapshot** (`boolean`) - Snapshot (Boolean)
- Default value: false
    - Default: `false`
  - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
    - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
      - Range: .. - 100
    - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
    - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
    - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **monitoring** (`object`) - Monitoring (Object)

Elements:
- snmp_traps
- syslogs
- tacacs
- policies
  - **snmp_traps** (`array`) - SNMP Traps (List - Object)

Elements:
- name (required)
- description
- destinations
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **destinations** (`array`) - Destinations (List - Object)

Elements:
- hostname_ip (required)
- port
- version
- community (required)
- security
- mg...
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **port** (`integer`) - Port (Integer)
- Default value: 162
- Minimum value: 1
- Maximum value: 65535
        - Default: `162` | Range: 1 - 65535
      - **version** (`string`) - Version (String)
- Default value: v2c
- Allowed values: v1, v2c, v3
        - Allowed: `v1`, `v2c`, `v3` | Default: `v2c`
      - **community** (`string`) **(required)** - Community (String)
- Minimum length: 1
- Maximum length: 32
        - Length: 1 - 32
      - **security** (`string`) - Security (String)
- Default value: priv
- Allowed values: noauth, auth, priv
        - Allowed: `noauth`, `auth`, `priv` | Default: `priv`
      - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
        - Allowed: `inb`, `oob` | Default: `inb`
  - **syslogs** (`array`) - Syslogs (List - Object)

Elements:
- name (required)
- description
- admin_state
- format
- show_millisecond
- show_time...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **format** (`string`) - Format (String)
- Default value: aci
- Allowed values: aci, nxos, enhanced-log
      - Allowed: `aci`, `nxos`, `enhanced-log` | Default: `aci`
    - **show_millisecond** (`boolean`) - Show Millisecond (Boolean)
- Default value: false
      - Default: `false`
    - **show_timezone** (`boolean`) - Show Timezone (Boolean)
- Default value: false
      - Default: `false`
    - **local_admin_state** (`boolean`) - Local Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **local_severity** (`string`) - Local Severity (String)
- Default value: information
- Allowed values: emergencies, alerts, critical, errors, warnings, ...
      - Allowed: `emergencies`, `alerts`, `critical`, `errors`, `warnings`, `notifications`, `information`, `debugging` | Default: `information`
    - **console_admin_state** (`boolean`) - Console Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **console_severity** (`string`) - Console Severity (String)
- Default value: alerts
- Allowed values: emergencies, alerts, critical, errors, warnings, not...
      - Allowed: `emergencies`, `alerts`, `critical`, `errors`, `warnings`, `notifications`, `information`, `debugging` | Default: `alerts`
    - **destinations** (`array`) - Destinations (List - Object)

Elements:
- name
- hostname_ip (required)
- protocol
- port
- admin_state
- facility
- sev...
      - **name** (`string`) - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **protocol** (`string`) - Protocol (String)
- Allowed values: udp, tcp, ssl
        - Allowed: `udp`, `tcp`, `ssl`
      - **port** (`integer`) - Port (Integer)
- Default value: 514
- Minimum value: 1
- Maximum value: 65535
        - Default: `514` | Range: 1 - 65535
      - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
        - Default: `true`
      - **facility** (`string`) - Facility (String)
- Default value: local7
- Allowed values: local0, local1, local2, local3, local4, local5, local6, loca...
        - Allowed: `local0`, `local1`, `local2`, `local3`, `local4`, `local5`, `local6`, `local7` | Default: `local7`
      - **severity** (`string`) - Severity (String)
- Default value: warnings
- Allowed values: emergencies, alerts, critical, errors, warnings, notificat...
        - Allowed: `emergencies`, `alerts`, `critical`, `errors`, `warnings`, `notifications`, `information`, `debugging` | Default: `warnings`
      - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: inb
- Allowed values: inb, oob
        - Allowed: `inb`, `oob` | Default: `inb`
  - **tacacs** (`array`) - Tacacs (List - Object)

Elements:
- name (required)
- description
- destinations
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **destinations** (`array`) - Destinations (List - Object)

Elements:
- hostname_ip (required)
- port
- protocol
- key
- mgmt_epg
      - **hostname_ip** (`object`) **(required)** - Hostname IP (String, String)
      - **port** (`integer`) - Port (Integer)
- Default value: 49
- Minimum value: 1
- Maximum value: 65535
        - Default: `49` | Range: 1 - 65535
      - **protocol** (`string`) - Protocol (String)
- Default value: pap
- Allowed values: pap, chap, mschap
        - Allowed: `pap`, `chap`, `mschap` | Default: `pap`
      - **key** (`string`) - Key (String)
      - **mgmt_epg** (`string`) - MGMT EPG (String)
- Default value: oob
- Allowed values: inb, oob
        - Allowed: `inb`, `oob` | Default: `oob`
  - **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- description
- snmp_traps
- syslogs
- tacacs
- fault_severity_pol...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **snmp_traps** (`array`) - SNMP Traps (List - Object)

Elements:
- name (required)
- destination_group
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **destination_group** (`string`) - Destination Group (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **syslogs** (`array`) - Syslogs (List - Object)

Elements:
- name (required)
- description
- audit
- events
- faults
- session
- minimum_severit...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **audit** (`boolean`) - Audit (Boolean)
- Default value: true
        - Default: `true`
      - **events** (`boolean`) - Events (Boolean)
- Default value: true
        - Default: `true`
      - **faults** (`boolean`) - Faults (Boolean)
- Default value: true
        - Default: `true`
      - **session** (`boolean`) - Session (Boolean)
- Default value: false
        - Default: `false`
      - **minimum_severity** (`string`) - Minimum Severity (String)
- Default value: warnings
- Allowed values: emergencies, alerts, critical, errors, warnings, n...
        - Allowed: `emergencies`, `alerts`, `critical`, `errors`, `warnings`, `notifications`, `information`, `debugging` | Default: `warnings`
      - **destination_group** (`string`) - Destination Group (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **tacacs** (`array`) - Tacacs (List - Object)

Elements:
- name (required)
- audit
- destination_group
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **audit** (`boolean`) - Audit (Boolean)
      - **destination_group** (`string`) - Destination Group (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **fault_severity_policies** (`array`) - Fault Severity Policies (List - Object)

Elements:
- class (required)
- faults
      - **class** (`string`) **(required)** - Class (String)
        - Pattern: `^[a-zA-Z0-9]{1,64}$`
      - **faults** (`array`) - Faults (List - Object)

Elements:
- fault_id (required)
- description
- initial_severity
- target_severity
        - **fault_id** (`string`) **(required)** - Fault ID (String)
          - Pattern: `^F\d+$`
        - **description** (`string`) - Description (String)
          - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
        - **initial_severity** (`string`) - Initial Severity (String)
- Default value: inherit
- Allowed values: warning, minor, major, critical, squelched, inherit
          - Allowed: `warning`, `minor`, `major`, `critical`, `squelched`, `inherit` | Default: `inherit`
        - **target_severity** (`string`) - Target Severity (String)
- Default value: inherit
- Allowed values: warning, minor, major, critical, inherit
          - Allowed: `warning`, `minor`, `major`, `critical`, `inherit` | Default: `inherit`
- **span** (`object`) - Span (Object)

Elements:
- source_groups
- destination_groups
  - **source_groups** (`array`) - Source Groups (List - Object)

Elements:
- name (required)
- description
- admin_state
- sources
- destination (required...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
      - Default: `true`
    - **sources** (`array`) - Sources (List - Object)

Elements:
- name (required)
- description
- direction
- span_drop
- tenant
- vrf
- bridge_domai...
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
      - **direction** (`string`) - Direction (String)
- Default value: both
- Allowed values: in, out, both
        - Allowed: `in`, `out`, `both` | Default: `both`
      - **span_drop** (`boolean`) - Span Drop (Boolean)
- Default value: false
        - Default: `false`
      - **tenant** (`string`) - Tenant (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **vrf** (`string`) - VRF (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **bridge_domain** (`string`) - Bridge Domain (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **fabric_paths** (`array`) - Fabric Paths (List - Object)

Elements:
- node_id (required)
- pod_id
- module
- port (required)
        - **node_id** (`integer`) **(required)** - Node ID (Integer)
- Minimum value: 1
- Maximum value: 4000
          - Range: 1 - 4000
        - **pod_id** (`integer`) - Pod ID (Integer)
- Minimum value: 1
- Maximum value: 255
          - Range: 1 - 255
        - **module** (`integer`) - Module (Integer)
- Minimum value: 1
- Maximum value: 9
          - Range: 1 - 9
        - **port** (`integer`) **(required)** - Port (Integer)
- Minimum value: 1
- Maximum value: 127
          - Range: 1 - 127
    - **destination** (`object`) **(required)** - Destination (Object)

Elements:
- name (required)
- description
      - **name** (`string`) **(required)** - Name (String)
        - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
      - **description** (`string`) - Description (String)
        - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
      - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
        - Range: .. - 100
      - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
      - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
      - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
  - **destination_groups** (`array`) - Destination Groups (List - Object)

Elements:
- name (required)
- description
- ip
- source_prefix
- dscp
- flow_id
- mt...
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
    - **source_prefix** (`string`) - Source Prefix (String)
    - **dscp** (`object`) - DSCP (String, Integer)
- Default value: unspecified
      - Default: `unspecified`
    - **flow_id** (`integer`) - Flow ID (Integer)
- Default value: 1
- Minimum value: 1
- Maximum value: 1023
      - Default: `1` | Range: 1 - 1023
    - **mtu** (`integer`) - MTU (Integer)
- Default value: 1518
- Minimum value: 64
- Maximum value: 9216
      - Default: `1518` | Range: 64 - 9216
    - **ttl** (`integer`) - TTL (Integer)
- Default value: 64
- Minimum value: 1
- Maximum value: 255
      - Default: `64` | Range: 1 - 255
    - **version** (`integer`) - Version (Integer)
- Default value: 2
- Allowed values: 1, 2
      - Allowed: `1`, `2` | Default: `2`
    - **enforce_version** (`boolean`) - Enforce Version (Boolean)
- Default value: false
      - Default: `false`
    - **tenant** (`string`) - Tenant (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **application_profile** (`string`) - Application Profile (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **endpoint_group** (`string`) - Endpoint Group (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **expected_state** (`object`) - Expected State (Object)

Elements:
- minimum_health
- maximum_critical_faults
- maximum_major_faults
- maximum_minor_fau...
      - **minimum_health** (`integer`) - Minimum Health (Integer)
- Maximum value: 100
        - Range: .. - 100
      - **maximum_critical_faults** (`integer`) - Maximum Critical Faults (Integer)
      - **maximum_major_faults** (`integer`) - Maximum Major Faults (Integer)
      - **maximum_minor_faults** (`integer`) - Maximum Minor Faults (Integer)
- **smart_licensing** (`object`) - Smart Licensing (Object)

Elements:
- mode
- registration_token
- url
- proxy
  - **mode** (`string`) - Mode (String)
- Default value: smart-licensing
- Allowed values: cslu, smart-licensing, offline, plr, proxy, satellite, ...
    - Allowed: `cslu`, `smart-licensing`, `offline`, `plr`, `proxy`, `satellite`, `transport-gateway` | Default: `smart-licensing`
  - **registration_token** (`string`) - Registration Token (String)
- Minimum length: 1
- Maximum length: 512
    - Length: 1 - 512
  - **url** (`string`) - Url (String)
- Minimum length: 1
- Maximum length: 512
    - Length: 1 - 512
  - **proxy** (`object`) - Proxy (Object)

Elements:
- hostname_ip
- port
    - **hostname_ip** (`object`) - Hostname IP (String, String)
    - **port** (`integer`) - Port (Integer)
- Default value: 443
- Maximum value: 65535
      - Default: `443` | Range: .. - 65535
- **l2_mtu_policies** (`array`) - L2 MTU Policies (List - Object)

Elements:
- name (required)
- port_mtu_size
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **port_mtu_size** (`integer`) - Port MTU Size (Integer)
- Default value: 9000
- Maximum value: 9216
    - Default: `9000` | Range: .. - 9216
- **system_performance** (`object`) - System Performance (Object)

Elements:
- admin_state
- response_threshold
- top_slowest_requests
- calculation_window
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: false
    - Default: `false`
  - **response_threshold** (`integer`) - Response Threshold (Integer)
- Default value: 85000
- Minimum value: 40
- Maximum value: 85000
    - Default: `85000` | Range: 40 - 85000
  - **top_slowest_requests** (`integer`) - Top Slowest Requests (Integer)
top slowest in UI in API is topNRequests
- Default value: 5
- Minimum value: 1
- Maximum ...
    - Default: `5` | Range: 1 - 10
  - **calculation_window** (`integer`) - Calculation Window (Integer)
frequency in UI calculation_window in API
- Default value: 300
- Minimum value: 30
- Maximu...
    - Default: `300` | Range: 30 - 300
- **interface_policies** (`object`) - Interface Policies (Object)

Elements:
- link_level_policies
  - **link_level_policies** (`array`) - Link Level Policies (List - Object)

Elements:
- name (required)
- description
- link_debounce_interval
    - **name** (`string`) **(required)** - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **link_debounce_interval** (`integer`) - Link Debounce Interval (Integer)
- Maximum value: 5000
      - Range: .. - 5000
- **sr_mpls_global_configuration** (`object`) - Sr Mpls Global Configuration (Object)

Elements:
- sr_global_block_minimum
- sr_global_block_maximum
  - **sr_global_block_minimum** (`integer`) - Sr Global Block Minimum (Integer)
- Default value: 16000
- Minimum value: 16000
- Maximum value: 471804
    - Default: `16000` | Range: 16000 - 471804
  - **sr_global_block_maximum** (`integer`) - Sr Global Block Maximum (Integer)
- Default value: 23999
- Minimum value: 16000
- Maximum value: 471804
    - Default: `23999` | Range: 16000 - 471804
- **atomic_counter** (`object`) - Atomic Counter (Object)

Elements:
- mode
- admin_state (required)
  - **mode** (`string`) - Mode (String)
- Default value: trail
- Allowed values: path, trail
    - Allowed: `path`, `trail` | Default: `trail`
  - **admin_state** (`boolean`) **(required)** - Admin State (Boolean)
- **control_plane_mtu** (`object`) - Control Plane MTU (Object)

Elements:
- mtu
- apic_mtu_apply
  - **mtu** (`integer`) - MTU (Integer)
- Default value: 9000
- Minimum value: 576
- Maximum value: 9000
    - Default: `9000` | Range: 576 - 9000
  - **apic_mtu_apply** (`boolean`) - APIC MTU Apply (Boolean)
- **macsec_parameters_policies** (`array`) - Macsec Parameters Policies (List - Object)

Elements:
- name (required)
- description
- cipher_suite
- confidentiality_o...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **cipher_suite** (`string`) - Cipher Suite (String)
- Default value: gcm-aes-xpn-256
- Allowed values: gcm-aes-128, gcm-aes-256, gcm-aes-xpn-128, gcm-...
    - Allowed: `gcm-aes-128`, `gcm-aes-256`, `gcm-aes-xpn-128`, `gcm-aes-xpn-256` | Default: `gcm-aes-xpn-256`
  - **confidentiality_offset** (`string`) - Confidentiality Offset (String)
- Allowed values: offset-0, offset-30, offset-50
    - Allowed: `offset-0`, `offset-30`, `offset-50`
  - **key_server_priority** (`integer`) - Key Server Priority (Integer)
- Maximum value: 255
    - Range: .. - 255
  - **window_size** (`integer`) - Window Size (Integer)
- Default value: 64
- Maximum value: 4294967295
    - Default: `64` | Range: .. - 4294967295
  - **key_expiry_time** (`object`) - Key Expiry Time (String, Integer, Integer)
- Default value: disabled
    - Default: `disabled`
  - **security_policy** (`string`) - Security Policy (String)
- Default value: should-secure
- Allowed values: should-secure, must-secure
    - Allowed: `should-secure`, `must-secure` | Default: `should-secure`
- **macsec_keychain_policies** (`array`) - Macsec Keychain Policies (List - Object)

Elements:
- name (required)
- description
- key_policies
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **key_policies** (`array`) - Key Policies (List - Object)

Elements:
- name
- description
- key_name (required)
- pre_shared_key (required)
- start_t...
    - **name** (`string`) - Name (String)
      - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
    - **description** (`string`) - Description (String)
      - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
    - **key_name** (`string`) **(required)** - Key Name (String)
      - Pattern: `^[a-fA-F0-9]{0,64}$`
    - **pre_shared_key** (`string`) **(required)** - Pre Shared Key (String)
      - Pattern: `^[a-fA-F0-9]{0,64}$`
    - **start_time** (`object`) - Start Time (String, String)
- Default value: now
      - Default: `now`
    - **end_time** (`object`) - End Time (String, String)
- Default value: infinite
      - Default: `infinite`
- **macsec_interfaces_policies** (`array`) - Macsec Interfaces Policies (List - Object)

Elements:
- name (required)
- description
- admin_state
- macsec_parameters_...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **description** (`string`) - Description (String)
    - Pattern: `^[a-zA-Z0-9\\!#$%()*,-./:;@ _{|}~?&+]{1,128}$`
  - **admin_state** (`boolean`) - Admin State (Boolean)
- Default value: true
    - Default: `true`
  - **macsec_parameters_policy** (`string`) **(required)** - Macsec Parameters Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`
  - **macsec_keychain_policy** (`string`) **(required)** - Macsec Keychain Policy (String)
    - Pattern: `^[a-zA-Z0-9_.:-]{1,64}$`