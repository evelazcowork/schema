# SDWAN: security_policies

Security Policies (Object)

Elements:
- definitions
- feature_policies

## Attributes

- **definitions** (`object`) - Definitions (Object)

Elements:
- zone_based_firewall
- intrusion_prevention
  - **zone_based_firewall** (`array`) - Zone Based Firewall (List - Object)

Elements:
- name
- description (required)
- default_action_type (required)
- mode
-...
    - **name** (`string`) - Name (String)
      - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
    - **description** (`string`) **(required)** - Description (String)
    - **default_action_type** (`string`) **(required)** - Default Action Type (String)
- Allowed values: pass, drop
      - Allowed: `pass`, `drop`
    - **mode** (`string`) - Mode (String)
- Default value: security
- Allowed values: security, unified
      - Allowed: `security`, `unified` | Default: `security`
    - **rules** (`array`) - Rules (List - Object)

Elements:
- id (required)
- name (required)
- ip_type
- base_action (required)
- match_criterias
...
      - **id** (`integer`) **(required)** - ID (Integer)
- Minimum value: 1
- Maximum value: 65534
        - Range: 1 - 65534
      - **name** (`string`) **(required)** - Name (String)
      - **ip_type** (`string`) - IP Type (String)
- Default value: ipv4
- Allowed values: ipv4, ipv6
        - Allowed: `ipv4`, `ipv6` | Default: `ipv4`
      - **base_action** (`string`) **(required)** - Base Action (String)
- Allowed values: pass, drop, inspect
        - Allowed: `pass`, `drop`, `inspect`
      - **match_criterias** (`object`) - Match Criterias (Object)

Elements:
- source_data_prefix_lists
- source_ip_prefix
- source_ip_prefix_variable
- source_f...
        - **source_data_prefix_lists** (`array`) - Source Data Prefix Lists (List - String)
        - **source_ip_prefix** (`string`) - Source IP Prefix (String)
          - Pattern: `^(?:((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/(?:[1-9]|[12]\d|3[0-2]))(?:\s+((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/(?:[1-9]|[12]\d|3[0-2]))*$`
        - **source_ip_prefix_variable** (`string`) - Source IP Prefix Variable (String)
        - **source_fqdn_lists** (`array`) - Source FQDN Lists (List - String)
        - **source_fqdn** (`string`) - Source FQDN (String)
          - Pattern: `^(?=.{1,120}$)((\*|[a-zA-Z0-9-]{1,63})\.)+([a-zA-Z0-9-]{2,63})$`
        - **source_geo_locations** (`array`) - Source Geo Locations (List - String)
        - **source_port_lists** (`array`) - Source Port Lists (List - String)
        - **source_ports** (`array`) - Source Ports (List - Integer)
        - **source_port_ranges** (`array`) - Source Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
            - Range: .. - 65535
        - **destination_data_prefix_lists** (`array`) - Destination Data Prefix Lists (List - String)
        - **destination_ip_prefix** (`string`) - Destination IP Prefix (String)
          - Pattern: `^(?:((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/(?:[1-9]|[12]\d|3[0-2]))(?:\s+((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/(?:[1-9]|[12]\d|3[0-2]))*$`
        - **destination_ip_prefix_variable** (`string`) - Destination IP Prefix Variable (String)
        - **destination_fqdn_lists** (`array`) - Destination FQDN Lists (List - String)
        - **destination_fqdn** (`string`) - Destination FQDN (String)
          - Pattern: `^(?=.{1,120}$)((\*|[a-zA-Z0-9-]{1,63})\.)+([a-zA-Z0-9-]{2,63})$`
        - **destination_geo_locations** (`array`) - Destination Geo Locations (List - String)
        - **destination_port_lists** (`array`) - Destination Port Lists (List - String)
        - **destination_ports** (`array`) - Destination Ports (List - Integer)
        - **destination_port_ranges** (`array`) - Destination Port Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`integer`) **(required)** - From (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **to** (`integer`) **(required)** - To (Integer)
- Maximum value: 65535
            - Range: .. - 65535
        - **protocol_names** (`array`) - Protocol Names (List - String)
        - **protocols** (`array`) - Protocols (List - Integer)
        - **local_application_list** (`string`) - Local Application List (String)
          - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
      - **actions** (`object`) - Actions (Object)

Elements:
- log
        - **log** (`boolean`) - Log (Boolean)
    - **zone_pairs** (`array`) - Zone Pairs (List - Object)

Elements:
- source_zone (required)
- destination_zone (required)
      - **source_zone** (`object`) **(required)** - Source Zone (String, String)
      - **destination_zone** (`object`) **(required)** - Destination Zone (String, String)
  - **intrusion_prevention** (`array`) - Intrusion Prevention (List - Object)

Elements:
- name
- description (required)
- mode (required)
- inspection_mode (req...
    - **name** (`string`) - Name (String)
      - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
    - **description** (`string`) **(required)** - Description (String)
    - **mode** (`string`) **(required)** - Mode (String)
- Allowed values: security
      - Allowed: `security`
    - **inspection_mode** (`string`) **(required)** - Inspection Mode (String)
- Allowed values: protection, detection
      - Allowed: `protection`, `detection`
    - **log_level** (`string`) **(required)** - Log Level (String)
- Allowed values: emergency, alert, critical, error, warning, notice, informational, debug
      - Allowed: `emergency`, `alert`, `critical`, `error`, `warning`, `notice`, `informational`, `debug`
    - **signature_set** (`string`) **(required)** - Signature Set (String)
- Allowed values: balanced, connectivity, security
      - Allowed: `balanced`, `connectivity`, `security`
    - **target_vpns** (`array`) **(required)** - Target Vpns (List - Integer)
- **feature_policies** (`array`) - Feature Policies (List - Object)

Elements:
- name (required)
- description (required)
- mode
- use_case (required)
- fi...
  - **name** (`string`) **(required)** - Name (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **description** (`string`) **(required)** - Description (String)
  - **mode** (`string`) - Mode (String)
- Default value: security
- Allowed values: security, unified
    - Allowed: `security`, `unified` | Default: `security`
  - **use_case** (`string`) **(required)** - Use Case (String)
- Allowed values: custom
    - Allowed: `custom`
  - **firewall_policies** (`array`) - Firewall Policies (List - String)
  - **intrusion_prevention_policy** (`string`) - Intrusion Prevention Policy (String)
    - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
  - **unified_firewall_policies** (`array`) - Unified Firewall Policies (List - Object)

Elements:
- firewall_policy (required)
- zones (required)
    - **firewall_policy** (`string`) **(required)** - Firewall Policy (String)
      - Pattern: `^[A-Za-z0-9\-_]{1,32}$`
    - **zones** (`array`) **(required)** - Zones (List - Object)

Elements:
- source_zone (required)
- destination_zone (required)
      - **source_zone** (`object`) **(required)** - Source Zone (String, String)
      - **destination_zone** (`object`) **(required)** - Destination Zone (String, String)
  - **additional_settings** (`object`) - Additional Settings (Object)

Elements:
- firewall
- ips_url_amp
    - **firewall** (`object`) - Firewall (Object)

Elements:
- direct_internet_applications
- tcp_syn_flood_limit
- high_speed_logging
- audit_trail
- m...
      - **direct_internet_applications** (`boolean`) - Direct Internet Applications (Boolean)
      - **tcp_syn_flood_limit** (`integer`) - Tcp Syn Flood Limit (Integer)
- Minimum value: 1
- Maximum value: 4294967295
        - Range: 1 - 4294967295
      - **high_speed_logging** (`object`) - High Speed Logging (Object)

Elements:
- vpn_id (required)
- server_ip (required)
- server_port (required)
        - **vpn_id** (`integer`) **(required)** - VPN ID (Integer)
- Maximum value: 65530
          - Range: .. - 65530
        - **server_ip** (`string`) **(required)** - Server IP (String)
- IPv4 or IPv6 address
        - **server_port** (`integer`) **(required)** - Server Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
      - **audit_trail** (`boolean`) - Audit Trail (Boolean)
      - **match_stats_per_filter** (`boolean`) - Match Stats Per Filter (Boolean)
      - **max_incomplete_icmp_limit** (`integer`) - Max Incomplete Icmp Limit (Integer)
- Minimum value: 1
- Maximum value: 4294967295
        - Range: 1 - 4294967295
      - **max_incomplete_tcp_limit** (`integer`) - Max Incomplete Tcp Limit (Integer)
- Minimum value: 1
- Maximum value: 4294967295
        - Range: 1 - 4294967295
      - **max_incomplete_udp_limit** (`integer`) - Max Incomplete Udp Limit (Integer)
- Minimum value: 1
- Maximum value: 4294967295
        - Range: 1 - 4294967295
      - **unified_logging** (`string`) - Unified Logging (String)
- Allowed values: on, off
        - Allowed: `on`, `off`
      - **session_reclassify_allow** (`string`) - Session Reclassify Allow (String)
- Allowed values: on, off
        - Allowed: `on`, `off`
      - **icmp_unreachable_allow** (`string`) - Icmp Unreachable Allow (String)
- Allowed values: on, off
        - Allowed: `on`, `off`
    - **ips_url_amp** (`object`) - IPs Url Amp (Object)

Elements:
- external_syslog_server (required)
- failure_mode (required)
      - **external_syslog_server** (`object`) **(required)** - External Syslog Server (Object)

Elements:
- vpn_id (required)
- server_ip (required)
        - **vpn_id** (`integer`) **(required)** - VPN ID (Integer)
- Maximum value: 65530
          - Range: .. - 65530
        - **server_ip** (`string`) **(required)** - Server IP (String)
- IPv4 or IPv6 address
      - **failure_mode** (`string`) **(required)** - Failure Mode (String)
- Allowed values: open, close
        - Allowed: `open`, `close`