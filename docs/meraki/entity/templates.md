# MERAKI: templates

Templates (Object)

Elements:
- networks
- devices

## Attributes

- **networks** (`array`) - Networks (List - Object)

Elements:
- name (required)
- type (required)
- file
- configuration
  - **name** (`string`) **(required)** - Name (String)
  - **type** (`string`) **(required)** - Type (String)
- Allowed values: model, file
    - Allowed: `model`, `file`
  - **file** (`string`) - File (String)
  - **configuration** (`object`) - Configuration (Object)

Elements:
- name (required)
- managed
- time_zone
- tags
- enrollment_string
- notes
- product_t...
    - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **managed** (`boolean`) - Managed (Boolean)
    - **time_zone** (`string`) - Time Zone (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **tags** (`array`) - Tags (List - String)
    - **enrollment_string** (`string`) - Enrollment String (String)
- Minimum length: 1
- Maximum length: 1024
      - Length: 1 - 1024
    - **notes** (`string`) - Notes (String)
- Minimum length: 1
- Maximum length: 1024
      - Length: 1 - 1024
    - **product_types** (`array`) - Product Types (List - String)
    - **templates** (`array`) - Templates (List - String)
    - **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
    - **alerts_settings** (`object`) - Alerts Settings (Object)

Elements:
- default_destinations
- muting_by_port_schedules
- alerts
      - **default_destinations** (`object`) - Default Destinations (Object)

Elements:
- all_admins
- snmp
- emails
- http_server_ids
        - **all_admins** (`boolean`) - All Admins (Boolean)
        - **snmp** (`boolean`) - SNMP (Boolean)
        - **emails** (`array`) - Emails (List - String)
        - **http_server_ids** (`array`) - Http Server Ids (List - String)
      - **muting_by_port_schedules** (`boolean`) - Muting By Port Schedules (Boolean)
      - **alerts** (`array`) - Alerts (List - Object)

Elements:
- type (required)
- enabled
- alert_destinations
- filters
        - **type** (`string`) **(required)** - Type (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **alert_destinations** (`object`) - Alert Destinations (Object)

Elements:
- all_admins
- snmp
- emails
- http_server_ids
- sms_numbers
          - **all_admins** (`boolean`) - All Admins (Boolean)
          - **snmp** (`boolean`) - SNMP (Boolean)
          - **emails** (`array`) - Emails (List - String)
          - **http_server_ids** (`array`) - Http Server Ids (List - String)
          - **sms_numbers** (`array`) - Sms Numbers (List - String)
        - **filters** (`object`) - Filters (Object)

Elements:
- failure_type
- lookback_window
- min_duration
- name
- period
- priority
- regex
- selecto...
          - **failure_type** (`string`) - Failure Type (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **lookback_window** (`integer`) - Lookback Window (Integer)
          - **min_duration** (`integer`) - Min Duration (Integer)
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **period** (`integer`) - Period (Integer)
          - **priority** (`string`) - Priority (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **regex** (`string`) - Regex (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **selector** (`string`) - Selector (String)
- Minimum length: 1
- Maximum length: 4096
            - Length: 1 - 4096
          - **ssid_name** (`string`) - Ssid Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **tag** (`string`) - Tag (String)
- Minimum length: 1
- Maximum length: 255
            - Length: 1 - 255
          - **threshold** (`integer`) - Threshold (Integer)
          - **timeout** (`integer`) - Timeout (Integer)
          - **devices** (`array`) - Devices (List - String)
          - **conditions** (`array`) - Conditions (List - Object)

Elements:
- type (required)
- direction
- duration
- threshold
- unit
            - **type** (`string`) **(required)** - Type (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **direction** (`string`) - Direction (String)
- Allowed values: +, -
              - Allowed: `+`, `-`
            - **duration** (`integer`) - Duration (Integer)
            - **threshold** (`number`) - Threshold (Number)
            - **unit** (`string`) - Unit (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
    - **appliance** (`object`) - Appliance (Object)

Elements:
- connectivity_monitoring_destinations
- firewall
- sdwan_internet_policies
- content_filt...
      - **connectivity_monitoring_destinations** (`array`) - Connectivity Monitoring Destinations (List - Object)

Elements:
- ip (required)
- description
- default
        - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **description** (`string`) - Description (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **default** (`boolean`) - Default (Boolean)
      - **firewall** (`object`) - Firewall (Object)

Elements:
- settings_spoofing_protection_ip_source_guard_mode
- cellular_firewall_rules
- firewalled_...
        - **settings_spoofing_protection_ip_source_guard_mode** (`string`) - Settings Spoofing Protection IP Source Guard Mode (String)
- Allowed values: block, log
          - Allowed: `block`, `log`
        - **cellular_firewall_rules** (`array`) - Cellular Firewall Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- source_port
- s...
          - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
            - Allowed: `allow`, `deny`
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, icmp, icmp6, tcp, udp
            - Allowed: `any`, `icmp`, `icmp6`, `tcp`, `udp`
          - **source_port** (`object`) - Source Port (Integer, String)
          - **source_cidr** (`string`) - Source Cidr (String)
            - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|([0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(\/\d{1,3})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|([0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(\/\d{1,3})?))*$`
          - **destination_port** (`object`) - Destination Port (Integer, String)
          - **destination_cidr** (`string`) - Destination Cidr (String)
            - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|([0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(\/\d{1,3})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|([0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(\/\d{1,3})?))*$`
          - **source_policy_objects** (`array`) - Source Policy Objects (List - String)
          - **source_policy_object_groups** (`array`) - Source Policy Object Groups (List - String)
          - **destination_policy_objects** (`array`) - Destination Policy Objects (List - String)
          - **destination_policy_object_groups** (`array`) - Destination Policy Object Groups (List - String)
          - **source_vlans** (`array`) - Source Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv4_offset
- ipv6_offset
            - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
            - **ipv4_offset** (`integer`) - Ipv4 Offset (Integer)
- Minimum value: 1
- Maximum value: 254
              - Range: 1 - 254
            - **ipv6_offset** (`string`) - IPv6 Offset (String)
- IPv4 or IPv6 address
          - **destination_vlans** (`array`) - Destination Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv4_offset
- ipv6_offset
            - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
            - **ipv4_offset** (`integer`) - Ipv4 Offset (Integer)
- Minimum value: 1
- Maximum value: 254
              - Range: 1 - 254
            - **ipv6_offset** (`string`) - IPv6 Offset (String)
- IPv4 or IPv6 address
          - **syslog** (`boolean`) - Syslog (Boolean)
        - **firewalled_services** (`array`) - Firewalled Services (List - Object)

Elements:
- service_name (required)
- access (required)
- allowed_ips
          - **service_name** (`string`) **(required)** - Service Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **access** (`string`) **(required)** - Access (String)
- Allowed values: blocked, restricted, unrestricted
            - Allowed: `blocked`, `restricted`, `unrestricted`
          - **allowed_ips** (`array`) - Allowed IPs (List - String)
        - **inbound_cellular_firewall_rules** (`array`) - Inbound Cellular Firewall Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- source_...
          - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
            - Allowed: `allow`, `deny`
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, icmp, icmp6, tcp, udp
            - Allowed: `any`, `icmp`, `icmp6`, `tcp`, `udp`
          - **source_port** (`object`) - Source Port (Integer, String)
          - **source_cidr** (`string`) - Source Cidr (String)
            - Pattern: `^(?i:any|(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|:(?::[0-9a-fA-F]{1,4}){1,7}|::)(?:\d{1,3})?|(\d{1,3}\.){3}\d{1,3}(\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])$`
          - **destination_port** (`object`) - Destination Port (Integer, String)
          - **destination_cidr** (`string`) - Destination Cidr (String)
            - Pattern: `^(?i:any|(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,7}:|(?:[0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}|(?:[0-9a-fA-F]{1,4}:){1,5}(?::[0-9a-fA-F]{1,4}){1,2}|(?:[0-9a-fA-F]{1,4}:){1,4}(?::[0-9a-fA-F]{1,4}){1,3}|(?:[0-9a-fA-F]{1,4}:){1,3}(?::[0-9a-fA-F]{1,4}){1,4}|(?:[0-9a-fA-F]{1,4}:){1,2}(?::[0-9a-fA-F]{1,4}){1,5}|[0-9a-fA-F]{1,4}:(?::[0-9a-fA-F]{1,4}){1,6}|:(?::[0-9a-fA-F]{1,4}){1,7}|::)(?:\d{1,3})?|(\d{1,3}\.){3}\d{1,3}(\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])$`
          - **source_vlans** (`array`) - Source Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv6_offset
            - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
            - **ipv6_offset** (`string`) - IPv6 Offset (String)
- IPv4 or IPv6 address
          - **destination_vlans** (`array`) - Destination Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv6_offset
            - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
            - **ipv6_offset** (`string`) - IPv6 Offset (String)
- IPv4 or IPv6 address
          - **syslog** (`boolean`) - Syslog (Boolean)
        - **inbound_firewall_rules** (`object`) - Inbound Firewall Rules (Object)

Elements:
- rules
- syslog_default_rule
          - **rules** (`array`) - Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- source_port
- source_cidr
- desti...
            - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
              - Allowed: `allow`, `deny`
            - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, icmp, icmp6, tcp, udp
              - Allowed: `any`, `icmp`, `icmp6`, `tcp`, `udp`
            - **source_port** (`object`) - Source Port (Integer, String)
            - **source_cidr** (`string`) - Source Cidr (String)
              - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|(?:[0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(?:\/(?:12[0-8]|1[01][0-9]|[1-9][0-9]|[0-9]))?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|(?:[0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(?:\/(?:12[0-8]|1[01][0-9]|[1-9][0-9]|[0-9]))?)*)*$`
            - **destination_port** (`object`) - Destination Port (Integer, String)
            - **destination_cidr** (`string`) - Destination Cidr (String)
              - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|(?:[0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(?:\/(?:12[0-8]|1[01][0-9]|[1-9][0-9]|[0-9]))?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])|(?:[0-9a-fA-F]{0,4}:){2,7}[0-9a-fA-F]{0,4}(?:\/(?:12[0-8]|1[01][0-9]|[1-9][0-9]|[0-9]))?)*)*$`
            - **source_vlans** (`array`) - Source Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv6_offset
            - **destination_vlans** (`array`) - Destination Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv6_offset
            - **syslog** (`boolean`) - Syslog (Boolean)
          - **syslog_default_rule** (`boolean`) - Syslog Default Rule (Boolean)
        - **l3_firewall_rules** (`object`) - L3 Firewall Rules (Object)

Elements:
- rules
- syslog_default_rule
          - **rules** (`array`) - Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- source_port
- source_cidr
- desti...
            - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
              - Allowed: `allow`, `deny`
            - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, icmp, icmp6, tcp, udp
              - Allowed: `any`, `icmp`, `icmp6`, `tcp`, `udp`
            - **source_port** (`object`) - Source Port (Integer, String)
            - **source_cidr** (`string`) - Source Cidr (String)
              - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4]))(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])))*$`
            - **destination_port** (`object`) - Destination Port (Integer, String)
            - **destination_cidr** (`string`) - Destination Cidr (String)
              - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4]))(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?|VLAN\((?:[1-9]|[1-9]\d|[1-9]\d{2}|[1-3]\d{3}|40[0-8]\d|409[0-4])\)\.(?:\*|[1-9]|[1-9]\d|1\d\d|2[0-4]\d|25[0-4])))*$`
            - **source_policy_objects** (`array`) - Source Policy Objects (List - String)
            - **source_policy_object_groups** (`array`) - Source Policy Object Groups (List - String)
            - **destination_policy_objects** (`array`) - Destination Policy Objects (List - String)
            - **destination_policy_object_groups** (`array`) - Destination Policy Object Groups (List - String)
            - **source_vlans** (`array`) - Source Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv4_offset
- ipv6_offset
            - **destination_vlans** (`array`) - Destination Vlans (List - Object)

Elements:
- vlan_id (required)
- ipv4_offset
- ipv6_offset
            - **syslog** (`boolean`) - Syslog (Boolean)
          - **syslog_default_rule** (`boolean`) - Syslog Default Rule (Boolean)
        - **l7_firewall_rules** (`array`) - L7 Firewall Rules (List - Object)

Elements:
- policy
- type
- value
- value_countries
          - **policy** (`string`) - Policy (String)
- Allowed values: deny
            - Allowed: `deny`
          - **type** (`string`) - Type (String)
- Allowed values: application, applicationCategory, host, ipRange, port, blockedCountries, allowedCountrie...
            - Allowed: `application`, `applicationCategory`, `host`, `ipRange`, `port`, `blockedCountries`, `allowedCountries`
          - **value** (`string`) - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **value_countries** (`array`) - Value Countries (List - String)
        - **multicast_forwarding** (`object`) - Multicast Forwarding (Object)

Elements:
- rules (required)
          - **rules** (`array`) **(required)** - Rules (List - Object)

Elements:
- description (required)
- address (required)
- vlan_ids (required)
            - **description** (`string`) **(required)** - Description (String)
- Minimum length: 1
- Maximum length: 1024
              - Length: 1 - 1024
            - **address** (`string`) **(required)** - Address (String)
- Minimum length: 1
- Maximum length: 1024
              - Length: 1 - 1024
            - **vlan_ids** (`array`) **(required)** - Vlan Ids (List - String)
        - **one_to_many_nat_rules** (`array`) - One To Many Nat Rules (List - Object)

Elements:
- public_ip (required)
- uplink (required)
- port_rules (required)
          - **public_ip** (`string`) **(required)** - Public IP (String)
- IPv4 or IPv6 address
          - **uplink** (`string`) **(required)** - Uplink (String)
            - Pattern: `^internet\d+$`
          - **port_rules** (`array`) **(required)** - Port Rules (List - Object)

Elements:
- name
- protocol
- public_port
- local_ip
- local_port
- allowed_ips
            - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **protocol** (`string`) - Protocol (String)
- Allowed values: tcp, udp
              - Allowed: `tcp`, `udp`
            - **public_port** (`object`) - Public Port (Integer, String)
            - **local_ip** (`string`) - Local IP (String)
- IPv4 or IPv6 address
            - **local_port** (`object`) - Local Port (Integer, String)
            - **allowed_ips** (`array`) - Allowed IPs (List - String)
        - **one_to_one_nat_rules** (`array`) - One To One Nat Rules (List - Object)

Elements:
- name
- public_ip
- lan_ip (required)
- uplink
- allowed_inbound
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **public_ip** (`string`) - Public IP (String)
- IPv4 or IPv6 address
          - **lan_ip** (`string`) **(required)** - Lan IP (String)
- IPv4 or IPv6 address
          - **uplink** (`string`) - Uplink (String)
            - Pattern: `^internet\d+$`
          - **allowed_inbound** (`array`) - Allowed Inbound (List - Object)

Elements:
- protocol
- destination_ports
- allowed_ips
            - **protocol** (`string`) - Protocol (String)
- Allowed values: any, icmp-ping, tcp, udp
              - Allowed: `any`, `icmp-ping`, `tcp`, `udp`
            - **destination_ports** (`array`) - Destination Ports (List - String)
            - **allowed_ips** (`array`) - Allowed IPs (List - String)
        - **port_forwarding_rules** (`array`) - Port Forwarding Rules (List - Object)

Elements:
- name
- lan_ip (required)
- uplink
- public_port
- local_port
- allowe...
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **lan_ip** (`string`) **(required)** - Lan IP (String)
- IPv4 or IPv6 address
          - **uplink** (`string`) - Uplink (String)
- Allowed values: both, internet1, internet2, internet3
            - Allowed: `both`, `internet1`, `internet2`, `internet3`
          - **public_port** (`object`) - Public Port (Integer, String)
          - **local_port** (`object`) - Local Port (Integer, String)
          - **allowed_ips** (`array`) **(required)** - Allowed IPs (List - String)
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: tcp, udp
            - Allowed: `tcp`, `udp`
      - **sdwan_internet_policies** (`array`) - Sdwan Internet Policies (List - Object)

Elements:
- name (required)
- preferred_uplink (required)
- fail_over_criterion...
        - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **preferred_uplink** (`string`) **(required)** - Preferred Uplink (String)
- Allowed values: bestForVoIP, defaultUplink, loadBalancing, wan1, wan2
          - Allowed: `bestForVoIP`, `defaultUplink`, `loadBalancing`, `wan1`, `wan2`
        - **fail_over_criterion** (`string`) - Fail Over Criterion (String)
- Allowed values: poorPerformance, uplinkDown
          - Allowed: `poorPerformance`, `uplinkDown`
        - **performance_class** (`object`) - Performance Class (Object)

Elements:
- type
- builtin_performance_class_name
- custom_performance_class_name
          - **type** (`string`) - Type (String)
- Allowed values: builtin, custom
            - Allowed: `builtin`, `custom`
          - **builtin_performance_class_name** (`string`) - Builtin Performance Class Name (String)
- Allowed values: VoIP
            - Allowed: `VoIP`
          - **custom_performance_class_name** (`string`) - Custom Performance Class Name (String)
        - **traffic_filters** (`array`) **(required)** - Traffic Filters (List - Object)

Elements:
- type (required)
- value (required)
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: application, custom, majorApplication
            - Allowed: `application`, `custom`, `majorApplication`
          - **value** (`object`) **(required)** - Value (Object)

Elements:
- protocol
- source (required)
- destination (required)
            - **protocol** (`string`) - Protocol (String)
- Allowed values: any, icmp6, tcp, udp
              - Allowed: `any`, `icmp6`, `tcp`, `udp`
            - **source** (`object`) **(required)** - Source (Object)

Elements:
- port
- cidr
- vlan
- host
            - **destination** (`object`) **(required)** - Destination (Object)

Elements:
- port
- cidr
- applications
      - **content_filtering** (`object`) - Content Filtering (Object)

Elements:
- allowed_url_patterns
- blocked_url_patterns
- blocked_url_categories
- url_categ...
        - **allowed_url_patterns** (`array`) - Allowed Url Patterns (List - String)
        - **blocked_url_patterns** (`array`) - Blocked Url Patterns (List - String)
        - **blocked_url_categories** (`array`) - Blocked Url Categories (List - String)
        - **url_category_list_size** (`string`) - Url Category List Size (String)
- Allowed values: fullList, topSites
          - Allowed: `fullList`, `topSites`
      - **ports** (`array`) - Ports (List - Object)

Elements:
- port_id_ranges (required)
- enabled
- drop_untagged_traffic
- type
- vlan
- allowed_v...
        - **port_id_ranges** (`array`) **(required)** - Port ID Ranges (List - Object)

Elements:
- from (required)
- to (required)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **drop_untagged_traffic** (`boolean`) - Drop Untagged Traffic (Boolean)
        - **type** (`string`) - Type (String)
- Allowed values: access, trunk
          - Allowed: `access`, `trunk`
        - **vlan** (`object`) - Vlan (Integer, String)
        - **allowed_vlans** (`object`) - Allowed Vlans (Integer, String)
        - **access_policy** (`string`) - Access Policy (String)
- Allowed values: open, 8021x-radius, mac-radius, hybris-radius
          - Allowed: `open`, `8021x-radius`, `mac-radius`, `hybris-radius`
      - **prefixes_delegated_statics** (`array`) - Prefixes Delegated Statics (List - Object)

Elements:
- prefix
- origin
- description
- static_delegated_prefix_name (re...
        - **prefix** (`string`) - Prefix (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **origin** (`object`) - Origin (Object)

Elements:
- type
- interfaces
          - **type** (`string`) - Type (String)
- Allowed values: independent, internet
            - Allowed: `independent`, `internet`
          - **interfaces** (`array`) - Interfaces (List - String)
        - **description** (`string`) - Description (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **static_delegated_prefix_name** (`string`) **(required)** - Static Delegated Prefix Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **rf_profiles** (`array`) - Rf Profiles (List - Object)

Elements:
- name
- two_four_ghz_settings
- five_ghz_settings
- per_ssid_settings
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- min_bitrate
- ax
          - **min_bitrate** (`string`) - Min Bitrate (String)
- Allowed values: 1, 2, 5.5, 6, 9, 11, 12, 18, 24, 36, 48, 54
            - Allowed: `1`, `2`, `5.5`, `6`, `9`, `11`, `12`, `18`, `24`, `36`, `48`, `54`
          - **ax** (`boolean`) - Ax (Boolean)
        - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- min_bitrate
- ax
          - **min_bitrate** (`integer`) - Min Bitrate (Integer)
- Allowed values: 6, 9, 12, 18, 24, 36, 48, 54
            - Allowed: `6`, `9`, `12`, `18`, `24`, `36`, `48`, `54`
          - **ax** (`boolean`) - Ax (Boolean)
        - **per_ssid_settings** (`array`) - Per Ssid Settings (List - Object)

Elements:
- band_operation_mode
- band_steering
- ssid_name (required)
          - **band_operation_mode** (`string`) - Band Operation Mode (String)
- Allowed values: 2.4ghz, 5ghz, 6ghz, dual, multi
            - Allowed: `2.4ghz`, `5ghz`, `6ghz`, `dual`, `multi`
          - **band_steering** (`boolean`) - Band Steering (Boolean)
          - **ssid_name** (`string`) **(required)** - Ssid Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **security_intrusion** (`object`) - Security Intrusion (Object)

Elements:
- mode
- ids_rulesets
- protected_networks
        - **mode** (`string`) - Mode (String)
- Allowed values: detection, disabled, prevention
          - Allowed: `detection`, `disabled`, `prevention`
        - **ids_rulesets** (`string`) - Ids Rulesets (String)
- Allowed values: balanced, connectivity, security
          - Allowed: `balanced`, `connectivity`, `security`
        - **protected_networks** (`object`) - Protected Networks (Object)

Elements:
- use_default
- included_cidr
- excluded_cidr
          - **use_default** (`boolean`) - Use Default (Boolean)
          - **included_cidr** (`array`) - Included Cidr (List - String)
          - **excluded_cidr** (`array`) - Excluded Cidr (List - String)
      - **security_malware** (`object`) - Security Malware (Object)

Elements:
- mode (required)
- allowed_urls
- allowed_files
        - **mode** (`string`) **(required)** - Mode (String)
- Allowed values: disabled, enabled
          - Allowed: `disabled`, `enabled`
        - **allowed_urls** (`array`) - Allowed URLs (List - Object)

Elements:
- url (required)
- comment (required)
          - **url** (`string`) **(required)** - Url (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **allowed_files** (`array`) - Allowed Files (List - Object)

Elements:
- sha256 (required)
- comment (required)
          - **sha256** (`string`) **(required)** - Sha256 (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **settings** (`object`) - Settings (Object)

Elements:
- client_tracking_method
- deployment_mode
- dynamic_dns
        - **client_tracking_method** (`string`) - Client Tracking Method (String)
- Allowed values: IP address, MAC address, Unique client identifier
          - Allowed: `IP address`, `MAC address`, `Unique client identifier`
        - **deployment_mode** (`string`) - Deployment Mode (String)
- Allowed values: passthrough, routed
          - Allowed: `passthrough`, `routed`
        - **dynamic_dns** (`object`) - Dynamic DNS (Object)

Elements:
- prefix
- enabled
          - **prefix** (`string`) - Prefix (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **enabled** (`boolean`) - Enabled (Boolean)
      - **single_lan** (`object`) - Single Lan (Object)

Elements:
- subnet
- appliance_ip
- ipv6
- mandatory_dhcp
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **appliance_ip** (`string`) - Appliance IP (String)
- IPv4 or IPv6 address
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enabled
- prefix_assignments
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **prefix_assignments** (`array`) - Prefix Assignments (List - Object)

Elements:
- autonomous
- disabled (required)
- static_prefix
- static_appliance_ip6
...
            - **autonomous** (`boolean`) - Autonomous (Boolean)
            - **disabled** (`boolean`) **(required)** - Disabled (Boolean)
            - **static_prefix** (`string`) - Static Prefix (String)
- IPv4 or IPv6 address
            - **static_appliance_ip6** (`string`) - Static Appliance Ip6 (String)
- IPv4 or IPv6 address
            - **origin** (`object`) - Origin (Object)

Elements:
- type (required)
- interfaces
        - **mandatory_dhcp** (`boolean`) - Mandatory DHCP (Boolean)
      - **ssids** (`array`) - Ssids (List - Object)

Elements:
- name
- number
- enabled
- default_vlan_id
- auth_mode
- psk
- radius_servers
- encryp...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **number** (`string`) - Number (String)
- Allowed values: 1, 2, 3, 4
          - Allowed: `1`, `2`, `3`, `4`
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **default_vlan_id** (`object`) - Default Vlan ID (Integer, String)
        - **auth_mode** (`string`) - Auth Mode (String)
- Allowed values: 8021x-meraki, 8021x-radius, open, psk
          - Allowed: `8021x-meraki`, `8021x-radius`, `open`, `psk`
        - **psk** (`string`) - Psk (String)
- Minimum length: 1
- Maximum length: 64
          - Length: 1 - 64
        - **radius_servers** (`array`) - Radius Servers (List - Object)

Elements:
- host
- port
- secret
          - **host** (`string`) - Host (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **secret** (`string`) - Secret (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **encryption_mode** (`string`) - Encryption Mode (String)
- Allowed values: wep, wpa
          - Allowed: `wep`, `wpa`
        - **wpa_encryption_mode** (`string`) - Wpa Encryption Mode (String)
- Allowed values: WPA1 and WPA2, WPA2 only, WPA3 Transition Mode, WPA3 only
          - Allowed: `WPA1 and WPA2`, `WPA2 only`, `WPA3 Transition Mode`, `WPA3 only`
        - **visible** (`boolean`) - Visible (Boolean)
        - **dhcp_enforced_deauthentication** (`boolean`) - DHCP Enforced Deauthentication (Boolean)
        - **dot11w** (`object`) - Dot11W (Object)

Elements:
- enabled
- required
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **required** (`boolean`) - Required (Boolean)
      - **static_routes** (`array`) - Static Routes (List - Object)

Elements:
- name
- subnet
- gateway_ip
- gateway_vlan_id
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **gateway_ip** (`string`) - Gateway IP (String)
- IPv4 or IPv6 address
        - **gateway_vlan_id** (`object`) - Gateway Vlan ID (Integer, String)
      - **traffic_shaping** (`object`) - Traffic Shaping (Object)

Elements:
- global_bandwidth_limits
- custom_performance_classes
- rules
- uplink_bandwidth_li...
        - **global_bandwidth_limits** (`object`) - Global Bandwidth Limits (Object)

Elements:
- limit_up
- limit_down
          - **limit_up** (`integer`) - Limit Up (Integer)
- Maximum value: 1000000
            - Range: .. - 1000000
          - **limit_down** (`integer`) - Limit Down (Integer)
- Maximum value: 1000000
            - Range: .. - 1000000
        - **custom_performance_classes** (`array`) - Custom Performance Classes (List - Object)

Elements:
- name
- max_latency
- max_jitter
- max_loss_percentage
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **max_latency** (`integer`) - Max Latency (Integer)
- Minimum value: 1
- Maximum value: 1000
            - Range: 1 - 1000
          - **max_jitter** (`integer`) - Max Jitter (Integer)
- Minimum value: 1
- Maximum value: 1000
            - Range: 1 - 1000
          - **max_loss_percentage** (`integer`) - Max Loss Percentage (Integer)
- Minimum value: 1
- Maximum value: 100
            - Range: 1 - 100
        - **rules** (`object`) - Rules (Object)

Elements:
- rules
- default_rules
          - **rules** (`array`) - Rules (List - Object)

Elements:
- name (required)
- definitions (required)
- per_client_bandwidth_limits
- dscp_tag_val...
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **definitions** (`array`) **(required)** - Definitions (List - Object)

Elements:
- type (required)
- value (required)
            - **per_client_bandwidth_limits** (`object`) - Per Client Bandwidth Limits (Object)

Elements:
- settings
- bandwidth_limits
            - **dscp_tag_value** (`integer`) - DSCP Tag Value (Integer)
- Maximum value: 63
              - Range: .. - 63
            - **priority** (`string`) - Priority (String)
- Allowed values: low, normal, high
              - Allowed: `low`, `normal`, `high`
          - **default_rules** (`boolean`) - Default Rules (Boolean)
        - **uplink_bandwidth_limits** (`object`) - Uplink Bandwidth Limits (Object)

Elements:
- wan1
- wan2
- cellular
          - **wan1** (`object`) - Wan1 (Object)

Elements:
- limit_up
- limit_down
            - **limit_up** (`integer`) - Limit Up (Integer)
            - **limit_down** (`integer`) - Limit Down (Integer)
          - **wan2** (`object`) - Wan2 (Object)

Elements:
- limit_up
- limit_down
            - **limit_up** (`integer`) - Limit Up (Integer)
            - **limit_down** (`integer`) - Limit Down (Integer)
          - **cellular** (`object`) - Cellular (Object)

Elements:
- limit_up
- limit_down
            - **limit_up** (`integer`) - Limit Up (Integer)
            - **limit_down** (`integer`) - Limit Down (Integer)
        - **uplink_selection** (`object`) - Uplink Selection (Object)

Elements:
- default_uplink
- wan_traffic_uplink_preferences
- vpn_traffic_uplink_preferences
...
          - **default_uplink** (`string`) - Default Uplink (String)
- Allowed values: wan1, wan2
            - Allowed: `wan1`, `wan2`
          - **wan_traffic_uplink_preferences** (`array`) - WAN Traffic Uplink Preferences (List - Object)

Elements:
- name (required)
- traffic_filters (required)
- preferred_upl...
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **traffic_filters** (`array`) **(required)** - Traffic Filters (List - Object)

Elements:
- type (required)
- value (required)
            - **preferred_uplink** (`string`) **(required)** - Preferred Uplink (String)
- Allowed values: wan1, wan2
              - Allowed: `wan1`, `wan2`
          - **vpn_traffic_uplink_preferences** (`array`) - VPN Traffic Uplink Preferences (List - Object)

Elements:
- name (required)
- traffic_filters (required)
- preferred_upl...
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **traffic_filters** (`array`) **(required)** - Traffic Filters (List - Object)

Elements:
- type (required)
- value (required)
            - **preferred_uplink** (`string`) **(required)** - Preferred Uplink (String)
- Allowed values: bestForVoIP, defaultUplink, loadBalancing, wan1, wan2
              - Allowed: `bestForVoIP`, `defaultUplink`, `loadBalancing`, `wan1`, `wan2`
            - **fail_over_criterion** (`string`) - Fail Over Criterion (String)
- Allowed values: poorPerformance, uplinkDown
              - Allowed: `poorPerformance`, `uplinkDown`
            - **performance_class** (`object`) - Performance Class (Object)

Elements:
- type (required)
- builtin_performance_class_name
- custom_performance_class_name
          - **active_active_auto_vpn** (`boolean`) - Active Active Auto VPN (Boolean)
          - **load_balancing** (`boolean`) - Load Balancing (Boolean)
          - **failover_and_failback_immediate** (`boolean`) - Failover And Failback Immediate (Boolean)
        - **vpn_exclusions** (`object`) - VPN Exclusions (Object)

Elements:
- custom
- major_applications
          - **custom** (`array`) - Custom (List - Object)

Elements:
- protocol (required)
- destination
- port
            - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, dns, icmp, tcp, udp
              - Allowed: `any`, `dns`, `icmp`, `tcp`, `udp`
            - **destination** (`object`) - Destination (String, String)
            - **port** (`object`) - Port (Integer, String)
          - **major_applications** (`array`) - Major Applications (List - String)
      - **vlans** (`array`) - Vlans (List - Object)

Elements:
- name
- subnet
- appliance_ip
- template_vlan_type
- cidr
- mask
- ipv6
- dhcp_handlin...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **appliance_ip** (`string`) - Appliance IP (String)
- IPv4 or IPv6 address
        - **template_vlan_type** (`string`) - Template Vlan Type (String)
- Allowed values: same, unique
          - Allowed: `same`, `unique`
        - **cidr** (`string`) - Cidr (String)
          - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
        - **mask** (`integer`) - Mask (Integer)
- Maximum value: 32
          - Range: .. - 32
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- enabled
- prefix_assignments
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **prefix_assignments** (`array`) - Prefix Assignments (List - Object)

Elements:
- autonomous
- disabled (required)
- static_prefix
- static_appliance_ip6
...
            - **autonomous** (`boolean`) - Autonomous (Boolean)
            - **disabled** (`boolean`) **(required)** - Disabled (Boolean)
            - **static_prefix** (`string`) - Static Prefix (String)
- IPv4 or IPv6 address
            - **static_appliance_ip6** (`string`) - Static Appliance Ip6 (String)
- IPv4 or IPv6 address
            - **origin** (`object`) - Origin (Object)

Elements:
- type (required)
- interfaces
        - **dhcp_handling** (`string`) - DHCP Handling (String)
- Allowed values: Do not respond to DHCP requests, Relay DHCP to another server, Run a DHCP serve...
          - Allowed: `Do not respond to DHCP requests`, `Relay DHCP to another server`, `Run a DHCP server`
        - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
          - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
        - **mandatory_dhcp** (`boolean`) - Mandatory DHCP (Boolean)
        - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
          - **code** (`string`) **(required)** - Code (String)
            - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
            - Allowed: `hex`, `integer`, `ip`, `text`
          - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **dhcp_boot_options** (`boolean`) - DHCP Boot Options (Boolean)
        - **group_policy_name** (`string`) - Group Policy Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **vpn_nat_subnet** (`string`) - VPN Nat Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
        - **dhcp_boot_next_server** (`string`) - DHCP Boot Next Server (String)
- IPv4 or IPv6 address
        - **dhcp_boot_filename** (`string`) - DHCP Boot Filename (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
          - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
          - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **dns_nameservers** (`string`) - DNS Nameservers (String)
          - Pattern: `^(upstream_dns|google_dns|opendns|custom)$`
      - **vpn_bgp** (`object`) - VPN BGP (Object)

Elements:
- enabled (required)
- as_number
- ibgp_hold_timer
- neighbors
        - **enabled** (`boolean`) **(required)** - Enabled (Boolean)
        - **as_number** (`integer`) - AS Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
          - Range: 1 - 4294967295
        - **ibgp_hold_timer** (`integer`) - Ibgp Hold Timer (Integer)
- Minimum value: 12
- Maximum value: 240
          - Range: 12 - 240
        - **neighbors** (`array`) - Neighbors (List - Object)

Elements:
- ip
- ipv6
- remote_as_number (required)
- receive_limit
- allow_transit
- ebgp_ho...
          - **ip** (`string`) - IP (String)
- IPv4 or IPv6 address
          - **ipv6** (`string`) - IPv6 (String)
- IPv4 or IPv6 address
          - **remote_as_number** (`integer`) **(required)** - Remote AS Number (Integer)
- Minimum value: 1
- Maximum value: 4294967295
            - Range: 1 - 4294967295
          - **receive_limit** (`integer`) - Receive Limit (Integer)
- Maximum value: 2147483647
            - Range: .. - 2147483647
          - **allow_transit** (`boolean`) - Allow Transit (Boolean)
          - **ebgp_hold_timer** (`integer`) **(required)** - Ebgp Hold Timer (Integer)
- Minimum value: 12
- Maximum value: 240
            - Range: 12 - 240
          - **ebgp_multihop** (`integer`) **(required)** - Ebgp Multihop (Integer)
- Minimum value: 1
- Maximum value: 255
            - Range: 1 - 255
          - **source_interface** (`string`) - Source Interface (String)
- Minimum length: 1
- Maximum length: 10
            - Length: 1 - 10
          - **next_hop_ip** (`string`) - Next Hop IP (String)
- IPv4 or IPv6 address
          - **ttl_security** (`boolean`) - TTL Security (Boolean)
          - **password** (`string`) - Password (String)
- Minimum length: 5
- Maximum length: 64
            - Length: 5 - 64
      - **vpn_site_to_site_vpn** (`object`) - VPN Site To Site VPN (Object)

Elements:
- mode (required)
- hubs
- subnets
- subnet_nat
        - **mode** (`string`) **(required)** - Mode (String)
- Allowed values: hub, none, spoke
          - Allowed: `hub`, `none`, `spoke`
        - **hubs** (`array`) - Hubs (List - Object)

Elements:
- use_default_route
- hub_network_name (required)
          - **use_default_route** (`boolean`) - Use Default Route (Boolean)
          - **hub_network_name** (`string`) **(required)** - Hub Network Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **subnets** (`array`) - Subnets (List - Object)

Elements:
- local_subnet (required)
- use_vpn
- nat
          - **local_subnet** (`string`) **(required)** - Local Subnet (String)
            - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
          - **use_vpn** (`boolean`) - Use VPN (Boolean)
          - **nat** (`object`) - Nat (Object)

Elements:
- enabled
- remote_subnet
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **remote_subnet** (`string`) - Remote Subnet (String)
        - **subnet_nat** (`boolean`) - Subnet Nat (Boolean)
      - **warm_spare** (`object`) - Warm Spare (Object)

Elements:
- enabled (required)
- uplink_mode
- virtual_ip1
- virtual_ip2
- spare_device
        - **enabled** (`boolean`) **(required)** - Enabled (Boolean)
        - **uplink_mode** (`string`) - Uplink Mode (String)
- Allowed values: virtual, public
          - Allowed: `virtual`, `public`
        - **virtual_ip1** (`string`) - Virtual Ip1 (String)
- IPv4 or IPv6 address
        - **virtual_ip2** (`string`) - Virtual Ip2 (String)
- IPv4 or IPv6 address
        - **spare_device** (`string`) - Spare Device (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
    - **cellular_gateway** (`object`) - Cellular Gateway (Object)

Elements:
- connectivity_monitoring_destinations
- dhcp
- subnet_pool
- uplink_bandwidth_limi...
      - **connectivity_monitoring_destinations** (`array`) - Connectivity Monitoring Destinations (List - Object)

Elements:
- ip (required)
- description
- default
        - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **description** (`string`) - Description (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **default** (`boolean`) - Default (Boolean)
      - **dhcp** (`object`) - DHCP (Object)

Elements:
- dhcp_lease_time
- dns_nameservers
- dns_custom_nameservers
        - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 30 minutes, 1 hour, 4 hours, 12 hours, 1 day, 1 week
          - Allowed: `30 minutes`, `1 hour`, `4 hours`, `12 hours`, `1 day`, `1 week`
        - **dns_nameservers** (`string`) - DNS Nameservers (String)
          - Pattern: `^(upstream_dns|google_dns|opendns|custom)$`
        - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
      - **subnet_pool** (`object`) - Subnet Pool (Object)

Elements:
- mask
- cidr
        - **mask** (`integer`) - Mask (Integer)
- Maximum value: 32
          - Range: .. - 32
        - **cidr** (`string`) - Cidr (String)
          - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
      - **uplink_bandwidth_limits** (`object`) - Uplink Bandwidth Limits (Object)

Elements:
- limit_up
- limit_down
        - **limit_up** (`integer`) - Limit Up (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
        - **limit_down** (`integer`) - Limit Down (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
    - **firmware** (`object`) - Firmware (Object)

Elements:
- automatic_upgrade_window
- upgrade
- downgrade
      - **automatic_upgrade_window** (`object`) - Automatic Upgrade Window (Object)

Elements:
- day_of_week (required)
- hour_of_day (required)
        - **day_of_week** (`string`) **(required)** - Day Of Week (String)
- Allowed values: sunday, monday, tuesday, wednesday, thursday, friday, saturday
          - Allowed: `sunday`, `monday`, `tuesday`, `wednesday`, `thursday`, `friday`, `saturday`
        - **hour_of_day** (`string`) **(required)** - Hour Of Day (String)
- Allowed values: 0:00, 1:00, 2:00, 3:00, 4:00, 5:00, 6:00, 7:00, 8:00, 9:00, 10:00, 11:00, 12:00, ...
          - Allowed: `0:00`, `1:00`, `2:00`, `3:00`, `4:00`, `5:00`, `6:00`, `7:00`, `8:00`, `9:00`, `10:00`, `11:00`, `12:00`, `13:00`, `14:00`, `... +9 more`
      - **upgrade** (`object`) - Upgrade (Object)

Elements:
- products
        - **products** (`object`) - Products (Object)

Elements:
- switch
- switch_catalyst
- wireless
- appliance
- cellular_gateway
          - **switch** (`object`) - Switch (Object)

Elements:
- participate_in_next_beta_release
- next_upgrade
            - **participate_in_next_beta_release** (`boolean`) - Participate In Next Beta Release (Boolean)
            - **next_upgrade** (`object`) - Next Upgrade (Object)

Elements:
- local_time
- to_version (required)
          - **switch_catalyst** (`object`) - Switch Catalyst (Object)

Elements:
- participate_in_next_beta_release
- next_upgrade
            - **participate_in_next_beta_release** (`boolean`) - Participate In Next Beta Release (Boolean)
            - **next_upgrade** (`object`) - Next Upgrade (Object)

Elements:
- local_time
- to_version (required)
          - **wireless** (`object`) - Wireless (Object)

Elements:
- participate_in_next_beta_release
- next_upgrade
            - **participate_in_next_beta_release** (`boolean`) - Participate In Next Beta Release (Boolean)
            - **next_upgrade** (`object`) - Next Upgrade (Object)

Elements:
- local_time
- to_version (required)
- pre_download
          - **appliance** (`object`) - Appliance (Object)

Elements:
- participate_in_next_beta_release
- next_upgrade
            - **participate_in_next_beta_release** (`boolean`) - Participate In Next Beta Release (Boolean)
            - **next_upgrade** (`object`) - Next Upgrade (Object)

Elements:
- local_time
- to_version (required)
          - **cellular_gateway** (`object`) - Cellular Gateway (Object)

Elements:
- participate_in_next_beta_release
- next_upgrade
            - **participate_in_next_beta_release** (`boolean`) - Participate In Next Beta Release (Boolean)
            - **next_upgrade** (`object`) - Next Upgrade (Object)

Elements:
- local_time
- to_version (required)
      - **downgrade** (`object`) - Downgrade (Object)

Elements:
- products
        - **products** (`object`) - Products (Object)

Elements:
- switch
- switch_catalyst
- wireless
- appliance
- cellular_gateway
          - **switch** (`object`) - Switch (Object)

Elements:
- next_downgrade
            - **next_downgrade** (`object`) - Next Downgrade (Object)

Elements:
- local_time
- to_version (required)
- reasons (required)
          - **switch_catalyst** (`object`) - Switch Catalyst (Object)

Elements:
- next_downgrade
            - **next_downgrade** (`object`) - Next Downgrade (Object)

Elements:
- local_time
- to_version (required)
- reasons (required)
          - **wireless** (`object`) - Wireless (Object)

Elements:
- next_downgrade
            - **next_downgrade** (`object`) - Next Downgrade (Object)

Elements:
- local_time
- to_version (required)
- pre_download
- reasons (required)
          - **appliance** (`object`) - Appliance (Object)

Elements:
- next_downgrade
            - **next_downgrade** (`object`) - Next Downgrade (Object)

Elements:
- local_time
- to_version (required)
- reasons (required)
          - **cellular_gateway** (`object`) - Cellular Gateway (Object)

Elements:
- next_downgrade
            - **next_downgrade** (`object`) - Next Downgrade (Object)

Elements:
- local_time
- to_version (required)
- reasons (required)
    - **floor_plans** (`array`) - Floor Plans (List - Object)

Elements:
- name
- center
- bottom_left_corner
- bottom_right_corner
- top_left_corner
- to...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **center** (`object`) - Center (Object)

Elements:
- lat
- lng
        - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
          - Range: -90 - 90
        - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
          - Range: -180 - 180
      - **bottom_left_corner** (`object`) - Bottom Left Corner (Object)

Elements:
- lat
- lng
        - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
          - Range: -90 - 90
        - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
          - Range: -180 - 180
      - **bottom_right_corner** (`object`) - Bottom Right Corner (Object)

Elements:
- lat
- lng
        - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
          - Range: -90 - 90
        - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
          - Range: -180 - 180
      - **top_left_corner** (`object`) - Top Left Corner (Object)

Elements:
- lat
- lng
        - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
          - Range: -90 - 90
        - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
          - Range: -180 - 180
      - **top_right_corner** (`object`) - Top Right Corner (Object)

Elements:
- lat
- lng
        - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
          - Range: -90 - 90
        - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
          - Range: -180 - 180
      - **floor_number** (`integer`) - Floor Number (Integer)
- Minimum value: 1
- Maximum value: 256
        - Range: 1 - 256
      - **image_contents** (`string`) - Image Contents (String)
- Minimum length: 1
- Maximum length: 100000
        - Length: 1 - 100000
    - **group_policies** (`array`) - Group Policies (List - Object)

Elements:
- name
- scheduling
- bandwidth
- firewall_and_traffic_shaping
- content_filte...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **scheduling** (`object`) - Scheduling (Object)

Elements:
- enabled
- monday
- tuesday
- wednesday
- thursday
- friday
- saturday
- sunday
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **monday** (`object`) - Monday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **tuesday** (`object`) - Tuesday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **wednesday** (`object`) - Wednesday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **thursday** (`object`) - Thursday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **friday** (`object`) - Friday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **saturday** (`object`) - Saturday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
        - **sunday** (`object`) - Sunday (Object)

Elements:
- active
- from
- to
          - **active** (`boolean`) - Active (Boolean)
          - **from** (`string`) - From (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **to** (`string`) - To (String)
            - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
      - **bandwidth** (`object`) - Bandwidth (Object)

Elements:
- settings
- bandwidth_limits
        - **settings** (`string`) - Settings (String)
- Allowed values: custom, ignore, network default
          - Allowed: `custom`, `ignore`, `network default`
        - **bandwidth_limits** (`object`) - Bandwidth Limits (Object)

Elements:
- limit_up
- limit_down
          - **limit_up** (`integer`) - Limit Up (Integer)
- Maximum value: 1000000
            - Range: .. - 1000000
          - **limit_down** (`integer`) - Limit Down (Integer)
- Maximum value: 1000000
            - Range: .. - 1000000
      - **firewall_and_traffic_shaping** (`object`) - Firewall And Traffic Shaping (Object)

Elements:
- settings
- traffic_shaping_rules
- l3_firewall_rules
- l7_firewall_ru...
        - **settings** (`string`) - Settings (String)
- Allowed values: custom, ignore, network default
          - Allowed: `custom`, `ignore`, `network default`
        - **traffic_shaping_rules** (`array`) - Traffic Shaping Rules (List - Object)

Elements:
- definitions (required)
- per_client_bandwidth_limits
- dscp_tag_value...
          - **definitions** (`array`) **(required)** - Definitions (List - Object)

Elements:
- type (required)
- value (required)
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: application, applicationCategory, host, ipRange, localNet, port
              - Allowed: `application`, `applicationCategory`, `host`, `ipRange`, `localNet`, `port`
            - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **per_client_bandwidth_limits** (`object`) - Per Client Bandwidth Limits (Object)

Elements:
- settings
- bandwidth_limits
            - **settings** (`string`) - Settings (String)
- Allowed values: network default, ignore, custom
              - Allowed: `network default`, `ignore`, `custom`
            - **bandwidth_limits** (`object`) - Bandwidth Limits (Object)

Elements:
- limit_up
- limit_down
          - **dscp_tag_value** (`integer`) - DSCP Tag Value (Integer)
- Maximum value: 63
            - Range: .. - 63
          - **pcp_tag_value** (`integer`) - Pcp Tag Value (Integer)
- Maximum value: 7
            - Range: .. - 7
          - **priority** (`string`) - Priority (String)
- Allowed values: low, normal, high
            - Allowed: `low`, `normal`, `high`
        - **l3_firewall_rules** (`array`) - L3 Firewall Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- destination_port
- de...
          - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **policy** (`string`) **(required)** - Policy (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: tcp, udp, icmp, icmp6, any
            - Allowed: `tcp`, `udp`, `icmp`, `icmp6`, `any`
          - **destination_port** (`object`) - Destination Port (Integer, String)
          - **destination_cidr** (`string`) - Destination Cidr (String)
            - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
        - **l7_firewall_rules** (`array`) - L7 Firewall Rules (List - Object)

Elements:
- policy
- type
- value
          - **policy** (`string`) - Policy (String)
- Allowed values: deny
            - Allowed: `deny`
          - **type** (`string`) - Type (String)
- Allowed values: application, applicationCategory, host, ipRange, port
            - Allowed: `application`, `applicationCategory`, `host`, `ipRange`, `port`
          - **value** (`string`) - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **content_filtering** (`object`) - Content Filtering (Object)

Elements:
- allowed_url_patterns
- blocked_url_patterns
- blocked_url_categories
        - **allowed_url_patterns** (`object`) - Allowed Url Patterns (Object)

Elements:
- settings
- patterns
          - **settings** (`string`) - Settings (String)
- Allowed values: append, network default, override
            - Allowed: `append`, `network default`, `override`
          - **patterns** (`array`) - Patterns (List - String)
        - **blocked_url_patterns** (`object`) - Blocked Url Patterns (Object)

Elements:
- settings
- patterns
          - **settings** (`string`) - Settings (String)
- Allowed values: append, network default, override
            - Allowed: `append`, `network default`, `override`
          - **patterns** (`array`) - Patterns (List - String)
        - **blocked_url_categories** (`object`) - Blocked Url Categories (Object)

Elements:
- settings
- categories
          - **settings** (`string`) - Settings (String)
- Allowed values: append, network default, override
            - Allowed: `append`, `network default`, `override`
          - **categories** (`array`) - Categories (List - String)
      - **splash_auth_settings** (`string`) - Splash Auth Settings (String)
- Allowed values: bypass, network default
        - Allowed: `bypass`, `network default`
      - **vlan_tagging** (`object`) - Vlan Tagging (Object)

Elements:
- settings
- vlan_id
        - **settings** (`string`) - Settings (String)
- Allowed values: custom, ignore, network default
          - Allowed: `custom`, `ignore`, `network default`
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
      - **bonjour_forwarding** (`object`) - Bonjour Forwarding (Object)

Elements:
- settings
- rules
        - **settings** (`string`) - Settings (String)
- Allowed values: custom, ignore, network default
          - Allowed: `custom`, `ignore`, `network default`
        - **rules** (`array`) - Rules (List - Object)

Elements:
- description
- vlan_id (required)
- services (required)
          - **description** (`string`) - Description (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
          - **services** (`array`) **(required)** - Services (List - String)
    - **netflow** (`object`) - Netflow (Object)

Elements:
- collector_ip
- collector_port
- reporting
- eta
- eta_destination_port
      - **collector_ip** (`string`) - Collector IP (String)
- IPv4 or IPv6 address
      - **collector_port** (`integer`) - Collector Port (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
      - **reporting** (`boolean`) - Reporting (Boolean)
      - **eta** (`boolean`) - Eta (Boolean)
      - **eta_destination_port** (`integer`) - Eta Destination Port (Integer)
- Minimum value: 1
- Maximum value: 65535
        - Range: 1 - 65535
    - **settings** (`object`) - Settings (Object)

Elements:
- local_status_page_enabled
- secure_port
- named_vlans
- remote_status_page
- local_status...
      - **local_status_page_enabled** (`boolean`) - Local Status Page Enabled (Boolean)
      - **secure_port** (`boolean`) - Secure Port (Boolean)
      - **named_vlans** (`boolean`) - Named Vlans (Boolean)
      - **remote_status_page** (`boolean`) - Remote Status Page (Boolean)
      - **local_status_page_authentication** (`object`) - Local Status Page Authentication (Object)

Elements:
- enabled
- username
- password
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **username** (`string`) - Username (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **password** (`string`) - Password (String)
- Minimum length: 14
- Maximum length: 64
          - Length: 14 - 64
    - **snmp** (`object`) - SNMP (Object)

Elements:
- access
- community_string
- users
      - **access** (`string`) - Access (String)
- Allowed values: community, none, users
        - Allowed: `community`, `none`, `users`
      - **community_string** (`string`) - Community String (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **users** (`array`) - Users (List - Object)

Elements:
- username (required)
- passphrase (required)
        - **username** (`string`) **(required)** - Username (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **passphrase** (`string`) **(required)** - Passphrase (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
    - **switch** (`object`) - Switch (Object)

Elements:
- access_control_lists_rules
- access_policies
- alternate_management_interface
- dhcp_server...
      - **access_control_lists_rules** (`array`) - Access Control Lists Rules (List - Object)

Elements:
- comment
- policy (required)
- ip_version
- protocol (required)
-...
        - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
          - Allowed: `allow`, `deny`
        - **ip_version** (`string`) - IP Version (String)
- Allowed values: any, ipv4, ipv6
          - Allowed: `any`, `ipv4`, `ipv6`
        - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, tcp, udp
          - Allowed: `any`, `tcp`, `udp`
        - **vlan** (`object`) - Vlan (Integer, String)
        - **source_cidr** (`string`) - Source Cidr (String)
          - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
        - **source_port** (`object`) - Source Port (Integer, String)
        - **destination_cidr** (`string`) - Destination Cidr (String)
          - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
        - **destination_port** (`object`) - Destination Port (Integer, String)
      - **access_policies** (`array`) - Access Policies (List - Object)

Elements:
- name
- radius_servers
- radius
- guest_port_bouncing
- radius_accounting_se...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **radius_servers** (`array`) - Radius Servers (List - Object)

Elements:
- host
- port
- secret
- organization_radius_server_name
          - **host** (`string`) - Host (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **secret** (`string`) - Secret (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **organization_radius_server_name** (`string`) - Organization Radius Server Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **radius** (`object`) - Radius (Object)

Elements:
- critical_auth
- failed_auth_vlan_id
- re_authentication_interval
- cache
          - **critical_auth** (`object`) - Critical Auth (Object)

Elements:
- data_vlan_id
- voice_vlan_id
- suspend_port_bounce
            - **data_vlan_id** (`object`) - Data Vlan ID (Integer, String)
            - **voice_vlan_id** (`object`) - Voice Vlan ID (Integer, String)
            - **suspend_port_bounce** (`boolean`) - Suspend Port Bounce (Boolean)
          - **failed_auth_vlan_id** (`object`) - Failed Auth Vlan ID (Integer, String)
          - **re_authentication_interval** (`integer`) - Re Authentication Interval (Integer)
- Minimum value: 1
- Maximum value: 2147483647
            - Range: 1 - 2147483647
          - **cache** (`object`) - Cache (Object)

Elements:
- enabled
- timeout
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **timeout** (`integer`) - Timeout (Integer)
- Minimum value: 1
- Maximum value: 600
              - Range: 1 - 600
        - **guest_port_bouncing** (`boolean`) - Guest Port Bouncing (Boolean)
        - **radius_accounting_servers** (`array`) - Radius Accounting Servers (List - Object)

Elements:
- host
- port
- secret
- organization_radius_server_name
          - **host** (`string`) - Host (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
            - Range: .. - 65535
          - **secret** (`string`) - Secret (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **organization_radius_server_name** (`string`) - Organization Radius Server Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **radius_group_attribute** (`string`) - Radius Group Attribute (String)
- Allowed values: , 11
          - Allowed: ``, `11`
        - **host_mode** (`string`) - Host Mode (String)
- Allowed values: Multi-Auth, Multi-Domain, Multi-Host, Single-Host
          - Allowed: `Multi-Auth`, `Multi-Domain`, `Multi-Host`, `Single-Host`
        - **access_policy_type** (`string`) - Access Policy Type (String)
- Allowed values: 802.1x, Hybrid authentication, MAC authentication bypass
          - Allowed: `802.1x`, `Hybrid authentication`, `MAC authentication bypass`
        - **increase_access_speed** (`boolean`) - Increase Access Speed (Boolean)
        - **guest_vlan_id** (`object`) - Guest Vlan ID (Integer, String)
        - **voice_vlan_clients** (`boolean`) - Voice Vlan Clients (Boolean)
        - **url_redirect_walled_garden_ranges** (`array`) - Url Redirect Walled Garden Ranges (List - String)
        - **radius_testing** (`boolean`) - Radius Testing (Boolean)
        - **radius_coa_support** (`boolean`) - Radius Coa Support (Boolean)
        - **radius_accounting** (`boolean`) - Radius Accounting (Boolean)
        - **url_redirect_walled_garden** (`boolean`) - Url Redirect Walled Garden (Boolean)
        - **dot1x_control_direction** (`string`) - Dot1X Control Direction (String)
- Allowed values: both, inbound
          - Allowed: `both`, `inbound`
      - **alternate_management_interface** (`object`) - Alternate Management Interface (Object)

Elements:
- enabled
- vlan_id
- protocols
- switches
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **protocols** (`array`) - Protocols (List - String)
        - **switches** (`array`) - Switches (List - Object)

Elements:
- alternate_management_ip (required)
- subnet_mask
- gateway
- device (required)
          - **alternate_management_ip** (`string`) **(required)** - Alternate Management IP (String)
- IPv4 or IPv6 address
          - **subnet_mask** (`string`) - Subnet Mask (String)
            - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
          - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
          - **device** (`string`) **(required)** - Device (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **dhcp_server_policy** (`object`) - DHCP Server Policy (Object)

Elements:
- default_policy
- allowed_servers
- blocked_servers
- arp_inspection
- alerts_em...
        - **default_policy** (`string`) - Default Policy (String)
- Allowed values: allow, block
          - Allowed: `allow`, `block`
        - **allowed_servers** (`array`) - Allowed Servers (List - String)
        - **blocked_servers** (`array`) - Blocked Servers (List - String)
        - **arp_inspection** (`boolean`) - ARP Inspection (Boolean)
        - **alerts_email** (`boolean`) - Alerts Email (Boolean)
        - **arp_inspection_trusted_servers** (`array`) - ARP Inspection Trusted Servers (List - Object)

Elements:
- mac
- vlan
- ipv4_address
- trusted_server_name (required)
          - **mac** (`string`) - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
          - **vlan** (`object`) - Vlan (Integer, String)
          - **ipv4_address** (`string`) - Ipv4 Address (String)
- IPv4 or IPv6 address
          - **trusted_server_name** (`string`) **(required)** - Trusted Server Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **dscp_to_cos_mappings** (`array`) - DSCP To CoS Mappings (List - Object)

Elements:
- dscp (required)
- cos (required)
- title
        - **dscp** (`integer`) **(required)** - DSCP (Integer)
- Maximum value: 63
          - Range: .. - 63
        - **cos** (`integer`) **(required)** - CoS (Integer)
- Maximum value: 7
          - Range: .. - 7
        - **title** (`string`) - Title (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **link_aggregations** (`array`) - Link Aggregations (List - Object)

Elements:
- switch_ports
- switch_profile_ports
- link_aggregation_name (required)
        - **switch_ports** (`array`) - Switch Ports (List - Object)

Elements:
- port_id (required)
- device (required)
          - **port_id** (`object`) **(required)** - Port ID (Integer, String)
          - **device** (`string`) **(required)** - Device (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **switch_profile_ports** (`array`) - Switch Profile Ports (List - Object)

Elements:
- profile (required)
- port_id (required)
          - **profile** (`string`) **(required)** - Profile (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **port_id** (`object`) **(required)** - Port ID (Integer, String)
        - **link_aggregation_name** (`string`) **(required)** - Link Aggregation Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **mtu** (`object`) - MTU (Object)

Elements:
- default_mtu_size
- overrides
        - **default_mtu_size** (`integer`) - Default MTU Size (Integer)
- Minimum value: 1
- Maximum value: 9578
          - Range: 1 - 9578
        - **overrides** (`array`) - Overrides (List - Object)

Elements:
- switches
- switch_profiles
- mtu_size (required)
          - **switches** (`array`) - Switches (List - String)
          - **switch_profiles** (`array`) - Switch Profiles (List - String)
          - **mtu_size** (`integer`) **(required)** - MTU Size (Integer)
- Minimum value: 1
- Maximum value: 9578
            - Range: 1 - 9578
      - **port_schedules** (`array`) - Port Schedules (List - Object)

Elements:
- name
- port_schedule
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **port_schedule** (`object`) - Port Schedule (Object)

Elements:
- monday
- tuesday
- wednesday
- thursday
- friday
- saturday
- sunday
          - **monday** (`object`) - Monday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **tuesday** (`object`) - Tuesday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **wednesday** (`object`) - Wednesday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **thursday** (`object`) - Thursday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **friday** (`object`) - Friday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **saturday** (`object`) - Saturday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
          - **sunday** (`object`) - Sunday (Object)

Elements:
- active
- from
- to
            - **active** (`boolean`) - Active (Boolean)
            - **from** (`string`) - From (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
            - **to** (`string`) - To (String)
              - Pattern: `^(?:0:00|0:30|1:00|1:30|2:00|2:30|3:00|3:30|4:00|4:30|5:00|5:30|6:00|6:30|7:00|7:30|8:00|8:30|9:00|9:30|00:00|00:30|01:00|01:30|02:00|02:30|03:00|03:30|04:00|04:30|05:00|05:30|06:00|06:30|07:00|07:30|08:00|08:30|09:00|09:30|10:00|10:30|11:00|11:30|12:00|12:30|13:00|13:30|14:00|14:30|15:00|15:30|16:00|16:30|17:00|17:30|18:00|18:30|19:00|19:30|20:00|20:30|21:00|21:30|22:00|22:30|23:00|23:30|24:00)$`
      - **qos_rules** (`array`) - QoS Rules (List - Object)

Elements:
- vlan
- protocol
- dscp
- source_port
- source_port_range
- destination_port
- des...
        - **vlan** (`object`) - Vlan (Integer, String)
        - **protocol** (`string`) - Protocol (String)
- Allowed values: ANY, TCP, UDP
          - Allowed: `ANY`, `TCP`, `UDP`
        - **dscp** (`integer`) - DSCP (Integer)
- Minimum value: -1
- Maximum value: 63
          - Range: -1 - 63
        - **source_port** (`integer`) - Source Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **source_port_range** (`string`) - Source Port Range (String)
          - Pattern: `^([1-9]|[1-9]\d{1,3}|[1-5]\d{4}|6[0-4]\d{3}|65[0-4]\d{2}|655[0-2]\d|6553[0-5])-(\d|[1-9]\d{1,3}|[1-5]\d{4}|6[0-4]\d{3}|65[0-4]\d{2}|655[0-2]\d|6553[0-5])$`
        - **destination_port** (`integer`) - Destination Port (Integer)
- Maximum value: 65535
          - Range: .. - 65535
        - **destination_port_range** (`string`) - Destination Port Range (String)
          - Pattern: `^([1-9]|[1-9]\d{1,3}|[1-5]\d{4}|6[0-4]\d{3}|65[0-4]\d{2}|655[0-2]\d|6553[0-5])-(\d|[1-9]\d{1,3}|[1-5]\d{4}|6[0-4]\d{3}|65[0-4]\d{2}|655[0-2]\d|6553[0-5])$`
        - **qos_rule_name** (`string`) **(required)** - QoS Rule Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **routing_multicast** (`object`) - Routing Multicast (Object)

Elements:
- default_settings
- overrides
        - **default_settings** (`object`) - Default Settings (Object)

Elements:
- igmp_snooping
- flood_unknown_multicast_traffic
          - **igmp_snooping** (`boolean`) - IGMP Snooping (Boolean)
          - **flood_unknown_multicast_traffic** (`boolean`) - Flood Unknown Multicast Traffic (Boolean)
        - **overrides** (`array`) - Overrides (List - Object)

Elements:
- switch_profiles
- switches
- stacks
- igmp_snooping
- flood_unknown_multicast_tra...
          - **switch_profiles** (`array`) - Switch Profiles (List - String)
          - **switches** (`array`) - Switches (List - String)
          - **stacks** (`array`) - Stacks (List - String)
          - **igmp_snooping** (`boolean`) - IGMP Snooping (Boolean)
          - **flood_unknown_multicast_traffic** (`boolean`) - Flood Unknown Multicast Traffic (Boolean)
      - **routing_multicast_rendezvous_points** (`array`) - Routing Multicast Rendezvous Points (List - Object)

Elements:
- interface_ip (required)
- multicast_group (required)
- ...
        - **interface_ip** (`string`) **(required)** - Interface IP (String)
- IPv4 or IPv6 address
        - **multicast_group** (`object`) **(required)** - Multicast Group (String, String)
        - **rendezvous_point_name** (`string`) **(required)** - Rendezvous Point Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **routing_ospf** (`object`) - Routing OSPF (Object)

Elements:
- enabled
- hello_timer_in_seconds
- dead_timer_in_seconds
- areas
- v3
- md5_authentic...
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **hello_timer_in_seconds** (`integer`) - Hello Timer In Seconds (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **dead_timer_in_seconds** (`integer`) - Dead Timer In Seconds (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **areas** (`array`) - Areas (List - Object)

Elements:
- area_id (required)
- area_name (required)
- area_type (required)
          - **area_id** (`object`) **(required)** - Area ID (String, String, Integer)
          - **area_name** (`string`) **(required)** - Area Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **area_type** (`string`) **(required)** - Area Type (String)
- Allowed values: normal, nssa, stub
            - Allowed: `normal`, `nssa`, `stub`
        - **v3** (`object`) - V3 (Object)

Elements:
- enabled
- hello_timer_in_seconds
- dead_timer_in_seconds
- areas
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **hello_timer_in_seconds** (`integer`) - Hello Timer In Seconds (Integer)
- Minimum value: 1
- Maximum value: 65535
            - Range: 1 - 65535
          - **dead_timer_in_seconds** (`integer`) - Dead Timer In Seconds (Integer)
- Minimum value: 1
- Maximum value: 65535
            - Range: 1 - 65535
          - **areas** (`array`) - Areas (List - Object)

Elements:
- area_id (required)
- area_name (required)
- area_type (required)
            - **area_id** (`object`) **(required)** - Area ID (String, String, Integer)
            - **area_name** (`string`) **(required)** - Area Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **area_type** (`string`) **(required)** - Area Type (String)
- Allowed values: normal, nssa, stub
              - Allowed: `normal`, `nssa`, `stub`
        - **md5_authentication_key** (`object`) - MD5 Authentication Key (Object)

Elements:
- id
- passphrase
          - **id** (`integer`) - ID (Integer)
- Minimum value: 1
- Maximum value: 1234
            - Range: 1 - 1234
          - **passphrase** (`string`) - Passphrase (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **md5_authentication** (`boolean`) - MD5 Authentication (Boolean)
      - **settings** (`object`) - Settings (Object)

Elements:
- vlan
- use_combined_power
- power_exceptions
- uplink_client_sampling
- mac_blocklist
        - **vlan** (`object`) - Vlan (Integer, String)
        - **use_combined_power** (`boolean`) - Use Combined Power (Boolean)
        - **power_exceptions** (`array`) - Power Exceptions (List - Object)

Elements:
- power_type (required)
- device
          - **power_type** (`string`) **(required)** - Power Type (String)
- Allowed values: combined, redundant, useNetworkSetting
            - Allowed: `combined`, `redundant`, `useNetworkSetting`
          - **device** (`string`) - Device (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **uplink_client_sampling** (`boolean`) - Uplink Client Sampling (Boolean)
        - **mac_blocklist** (`boolean`) - MAC Blocklist (Boolean)
      - **storm_control** (`object`) - Storm Control (Object)

Elements:
- broadcast_threshold
- multicast_threshold
- unknown_unicast_threshold
- treat_these_...
        - **broadcast_threshold** (`integer`) - Broadcast Threshold (Integer)
- Minimum value: 1
- Maximum value: 100
          - Range: 1 - 100
        - **multicast_threshold** (`integer`) - Multicast Threshold (Integer)
- Minimum value: 1
- Maximum value: 100
          - Range: 1 - 100
        - **unknown_unicast_threshold** (`integer`) - Unknown Unicast Threshold (Integer)
- Minimum value: 1
- Maximum value: 100
          - Range: 1 - 100
        - **treat_these_traffic_types_as_one_threshold** (`array`) - Treat These Traffic Types AS One Threshold (List - String)
      - **stp** (`object`) - Stp (Object)

Elements:
- stp_bridge_priority
- rstp
        - **stp_bridge_priority** (`array`) - Stp Bridge Priority (List - Object)

Elements:
- switch_profiles
- switches
- stacks
- stp_priority (required)
          - **switch_profiles** (`array`) - Switch Profiles (List - String)
          - **switches** (`array`) - Switches (List - String)
          - **stacks** (`array`) - Stacks (List - String)
          - **stp_priority** (`integer`) **(required)** - Stp Priority (Integer)
- Maximum value: 61440
            - Range: .. - 61440
        - **rstp** (`boolean`) - Rstp (Boolean)
    - **switch_stacks** (`array`) - Switch Stacks (List - Object)

Elements:
- name
- devices
- routing_interfaces
- routing_static_routes
- routing_interfa...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **devices** (`array`) - Devices (List - String)
      - **routing_interfaces** (`array`) - Routing Interfaces (List - Object)

Elements:
- name
- subnet
- interface_ip
- multicast_routing
- vlan_id
- default_gat...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **interface_ip** (`string`) - Interface IP (String)
- IPv4 or IPv6 address
        - **multicast_routing** (`string`) - Multicast Routing (String)
- Allowed values: IGMP snooping querier, disabled, enabled
          - Allowed: `IGMP snooping querier`, `disabled`, `enabled`
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **default_gateway** (`string`) - Default Gateway (String)
- IPv4 or IPv6 address
        - **static_v4_dns1** (`string`) - Static V4 Dns1 (String)
- IPv4 or IPv6 address
        - **static_v4_dns2** (`string`) - Static V4 Dns2 (String)
- IPv4 or IPv6 address
        - **uplink_v4** (`boolean`) - Uplink V4 (Boolean)
        - **uplink_v6** (`boolean`) - Uplink V6 (Boolean)
        - **ospf_settings** (`object`) - OSPF Settings (Object)

Elements:
- area
- cost
- is_passive
          - **area** (`object`) - Area (String, String, Integer)
          - **cost** (`integer`) - Cost (Integer)
- Minimum value: 1
- Maximum value: 65535
            - Range: 1 - 65535
          - **is_passive** (`boolean`) - Is Passive (Boolean)
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- assignment_mode
- prefix
- address
- gateway
- static_v6_dns1
- static_v6_dns2
          - **assignment_mode** (`string`) - Assignment Mode (String)
- Allowed values: eui-64, static
            - Allowed: `eui-64`, `static`
          - **prefix** (`string`) - Prefix (String)
- IPv4 or IPv6 address
          - **address** (`string`) - Address (String)
- IPv4 or IPv6 address
          - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
          - **static_v6_dns1** (`string`) - Static V6 Dns1 (String)
- IPv4 or IPv6 address
          - **static_v6_dns2** (`string`) - Static V6 Dns2 (String)
- IPv4 or IPv6 address
        - **dhcp** (`object`) - DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_option
- dns_custom_nam...
          - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
            - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
          - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
          - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
            - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
          - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
            - Allowed: `custom`, `googlePublicDns`, `openDns`
          - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
          - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
          - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
            - **code** (`string`) **(required)** - Code (String)
              - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
              - Allowed: `hex`, `integer`, `ip`, `text`
            - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
            - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
            - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
            - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
              - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **boot_options** (`boolean`) - Boot Options (Boolean)
      - **routing_static_routes** (`array`) - Routing Static Routes (List - Object)

Elements:
- name
- subnet
- next_hop_ip
- advertise_via_ospf
- prefer_over_ospf_r...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **next_hop_ip** (`string`) - Next Hop IP (String)
- IPv4 or IPv6 address
        - **advertise_via_ospf** (`boolean`) - Advertise Via OSPF (Boolean)
        - **prefer_over_ospf_routes** (`boolean`) - Prefer Over OSPF Routes (Boolean)
        - **management_next_hop** (`string`) - Management Next Hop (String)
- IPv4 or IPv6 address
      - **routing_interfaces_dhcp** (`object`) - Routing Interfaces DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_opti...
        - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
          - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
        - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
        - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
          - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
        - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
          - Allowed: `custom`, `googlePublicDns`, `openDns`
        - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
        - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
        - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
          - **code** (`string`) **(required)** - Code (String)
            - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
            - Allowed: `hex`, `integer`, `ip`, `text`
          - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
          - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
          - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **boot_options** (`boolean`) - Boot Options (Boolean)
    - **syslog_servers** (`array`) - Syslog Servers (List - Object)

Elements:
- host (required)
- port (required)
- roles (required)
      - **host** (`string`) **(required)** - Host (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **port** (`integer`) **(required)** - Port (Integer)
- Maximum value: 65535
        - Range: .. - 65535
      - **roles** (`array`) **(required)** - Roles (List - String)
    - **vlan_profiles** (`array`) - Vlan Profiles (List - Object)

Elements:
- name (required)
- vlan_names (required)
- vlan_groups
- iname
      - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 255
        - Length: 1 - 255
      - **vlan_names** (`array`) **(required)** - Vlan Names (List - Object)

Elements:
- name (required)
- vlan_id (required)
- adaptive_policy_group
        - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 32
          - Length: 1 - 32
        - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
        - **adaptive_policy_group** (`object`) - Adaptive Policy Group (Integer, String)
      - **vlan_groups** (`array`) - Vlan Groups (List - Object)

Elements:
- name (required)
- vlan_ids (required)
        - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 32
          - Length: 1 - 32
        - **vlan_ids** (`object`) **(required)** - Vlan Ids (Integer, String)
      - **iname** (`string`) - Iname (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
    - **vlan_profiles_assignments** (`array`) - Vlan Profiles Assignments (List - Object)

Elements:
- devices
- stacks
- vlan_profile_iname (required)
      - **devices** (`array`) - Devices (List - String)
      - **stacks** (`array`) - Stacks (List - String)
      - **vlan_profile_iname** (`string`) **(required)** - Vlan Profile Iname (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
    - **webhooks** (`object`) - Webhooks (Object)

Elements:
- http_servers
- payload_templates
      - **http_servers** (`array`) - Http Servers (List - Object)

Elements:
- name (required)
- url
- shared_secret
- payload_template
        - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **url** (`string`) - Url (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **shared_secret** (`string`) - Shared Secret (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **payload_template** (`object`) - Payload Template (Object)

Elements:
- payload_template_id
- name
          - **payload_template_id** (`string`) - Payload Template ID (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **payload_templates** (`array`) - Payload Templates (List - Object)

Elements:
- name (required)
- body
- body_file
- headers
- headers_file
        - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **body** (`string`) - Body (String)
- Minimum length: 1
- Maximum length: 4096
          - Length: 1 - 4096
        - **body_file** (`string`) - Body File (String)
- Minimum length: 1
- Maximum length: 4096
          - Length: 1 - 4096
        - **headers** (`array`) - Headers (List - Object)

Elements:
- name (required)
- template
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **template** (`string`) - Template (String)
- Minimum length: 1
- Maximum length: 4096
            - Length: 1 - 4096
        - **headers_file** (`string`) - Headers File (String)
- Minimum length: 1
- Maximum length: 4096
          - Length: 1 - 4096
    - **wireless** (`object`) - Wireless (Object)

Elements:
- name
- ethernet_ports_profiles_set_default
- air_marshal_rules
- air_marshal_settings
- a...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **ethernet_ports_profiles_set_default** (`string`) - Ethernet Ports Profiles Set Default (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **air_marshal_rules** (`array`) - Air Marshal Rules (List - Object)

Elements:
- type
- match
- rule_name (required)
        - **type** (`string`) - Type (String)
- Allowed values: alert, allow, block
          - Allowed: `alert`, `allow`, `block`
        - **match** (`object`) - Match (Object)

Elements:
- type
- string
          - **type** (`string`) - Type (String)
- Allowed values: bssid, contains, exact, wildcard
            - Allowed: `bssid`, `contains`, `exact`, `wildcard`
          - **string** (`string`) - String (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **rule_name** (`string`) **(required)** - Rule Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **air_marshal_settings** (`object`) - Air Marshal Settings (Object)

Elements:
- default_policy (required)
        - **default_policy** (`string`) **(required)** - Default Policy (String)
- Allowed values: allow, block
          - Allowed: `allow`, `block`
      - **alternate_management_interface** (`object`) - Alternate Management Interface (Object)

Elements:
- enabled
- vlan_id
- protocols
- access_points
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **protocols** (`array`) - Protocols (List - String)
        - **access_points** (`array`) - Access Points (List - Object)

Elements:
- alternate_management_ip (required)
- subnet_mask
- gateway
- dns1
- dns2
- de...
          - **alternate_management_ip** (`string`) **(required)** - Alternate Management IP (String)
- IPv4 or IPv6 address
          - **subnet_mask** (`string`) - Subnet Mask (String)
            - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
          - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
          - **dns1** (`string`) - Dns1 (String)
- IPv4 or IPv6 address
          - **dns2** (`string`) - Dns2 (String)
- IPv4 or IPv6 address
          - **device** (`string`) **(required)** - Device (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **billing** (`object`) - Billing (Object)

Elements:
- currency
- plans
        - **currency** (`string`) - Currency (String)
- Minimum length: 1
- Maximum length: 3
          - Length: 1 - 3
        - **plans** (`array`) - Plans (List - Object)

Elements:
- id
- price (required)
- bandwidth_limits (required)
- time_limit (required)
          - **id** (`string`) - ID (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **price** (`number`) **(required)** - Price (Number)
- Maximum value: 1000
            - Range: .. - 1000
          - **bandwidth_limits** (`object`) **(required)** - Bandwidth Limits (Object)

Elements:
- limit_up
- limit_down
            - **limit_up** (`integer`) - Limit Up (Integer)
- Maximum value: 1000000
              - Range: .. - 1000000
            - **limit_down** (`integer`) - Limit Down (Integer)
- Maximum value: 1000000
              - Range: .. - 1000000
          - **time_limit** (`string`) **(required)** - Time Limit (String)
- Allowed values: 1 day, 1 hour, 1 week, 30 days
            - Allowed: `1 day`, `1 hour`, `1 week`, `30 days`
      - **bluetooth_settings** (`object`) - Bluetooth Settings (Object)

Elements:
- uuid
- major_minor_assignment_mode
- major
- minor
- scanning
- advertising
        - **uuid** (`string`) - Uuid (String)
          - Pattern: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{3,4}-[0-9a-fA-F]{12}$`
        - **major_minor_assignment_mode** (`string`) - Major Minor Assignment Mode (String)
- Allowed values: Non-unique, Unique
          - Allowed: `Non-unique`, `Unique`
        - **major** (`integer`) - Major (Integer)
- Maximum value: 31
          - Range: .. - 31
        - **minor** (`integer`) - Minor (Integer)
- Maximum value: 63
          - Range: .. - 63
        - **scanning** (`boolean`) - Scanning (Boolean)
        - **advertising** (`boolean`) - Advertising (Boolean)
      - **electronic_shelf_label** (`object`) - Electronic Shelf Label (Object)

Elements:
- hostname
- enabled
        - **hostname** (`string`) - Hostname (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **enabled** (`boolean`) - Enabled (Boolean)
      - **ethernet_ports_profiles** (`array`) - Ethernet Ports Profiles (List - Object)

Elements:
- name
- ports
- usb_ports
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **ports** (`array`) - Ports (List - Object)

Elements:
- name (required)
- enabled
- ssid_name
- psk_group_name
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **ssid_name** (`string`) - Ssid Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **psk_group_name** (`string`) - Psk Group Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **usb_ports** (`array`) - Usb Ports (List - Object)

Elements:
- name (required)
- enabled
- ssid_name
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **ssid_name** (`string`) - Ssid Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **ethernet_ports_profiles_assign** (`object`) - Ethernet Ports Profiles Assign (Object)

Elements:
- devices (required)
- profile_name (required)
        - **devices** (`array`) **(required)** - Devices (List - String)
        - **profile_name** (`string`) **(required)** - Profile Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **rf_profiles** (`array`) - Rf Profiles (List - Object)

Elements:
- name
- min_bitrate_type
- band_selection_type
- ap_band_settings
- two_four_ghz...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **min_bitrate_type** (`string`) - Min Bitrate Type (String)
- Allowed values: band, ssid
          - Allowed: `band`, `ssid`
        - **band_selection_type** (`string`) - Band Selection Type (String)
- Allowed values: ap, ssid
          - Allowed: `ap`, `ssid`
        - **ap_band_settings** (`object`) - Ap Band Settings (Object)

Elements:
- band_operation_mode
- bands
- band_steering
          - **band_operation_mode** (`string`) - Band Operation Mode (String)
- Allowed values: 2.4ghz, 5ghz, 6ghz, dual, multi
            - Allowed: `2.4ghz`, `5ghz`, `6ghz`, `dual`, `multi`
          - **bands** (`array`) - Bands (List - String)
          - **band_steering** (`boolean`) - Band Steering (Boolean)
        - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- max_power
- min_power
- min_bitrate
- valid_auto_channels
- rxsop
- ax
          - **max_power** (`integer`) - Max Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_power** (`integer`) - Min Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_bitrate** (`string`) - Min Bitrate (String)
- Allowed values: 1, 2, 5.5, 6, 9, 11, 12, 18, 24, 36, 48, 54
            - Allowed: `1`, `2`, `5.5`, `6`, `9`, `11`, `12`, `18`, `24`, `36`, `48`, `54`
          - **valid_auto_channels** (`array`) - Valid Auto Channels (List - Integer)
          - **rxsop** (`integer`) - Rxsop (Integer)
- Minimum value: -95
- Maximum value: -65
            - Range: -95 - -65
          - **ax** (`boolean`) - Ax (Boolean)
        - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- max_power
- min_power
- min_bitrate
- valid_auto_channels
- channel_width
- rxso...
          - **max_power** (`integer`) - Max Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_power** (`integer`) - Min Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_bitrate** (`integer`) - Min Bitrate (Integer)
- Allowed values: 6, 9, 12, 18, 24, 36, 48, 54
            - Allowed: `6`, `9`, `12`, `18`, `24`, `36`, `48`, `54`
          - **valid_auto_channels** (`array`) - Valid Auto Channels (List - Integer)
          - **channel_width** (`string`) - Channel Width (String)
- Allowed values: auto, 20, 40, 80
            - Allowed: `auto`, `20`, `40`, `80`
          - **rxsop** (`integer`) - Rxsop (Integer)
- Minimum value: -95
- Maximum value: -65
            - Range: -95 - -65
        - **six_ghz_settings** (`object`) - Six Ghz Settings (Object)

Elements:
- max_power
- min_power
- min_bitrate
- valid_auto_channels
- channel_width
- rxsop
          - **max_power** (`integer`) - Max Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_power** (`integer`) - Min Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
          - **min_bitrate** (`integer`) - Min Bitrate (Integer)
- Allowed values: 6, 9, 12, 18, 24, 36, 48, 54
            - Allowed: `6`, `9`, `12`, `18`, `24`, `36`, `48`, `54`
          - **valid_auto_channels** (`array`) - Valid Auto Channels (List - Integer)
          - **channel_width** (`string`) - Channel Width (String)
- Allowed values: auto, 0, 20, 40, 80, 160
            - Allowed: `auto`, `0`, `20`, `40`, `80`, `160`
          - **rxsop** (`integer`) - Rxsop (Integer)
- Minimum value: -95
- Maximum value: -65
            - Range: -95 - -65
        - **transmission** (`boolean`) - Transmission (Boolean)
        - **per_ssid_settings** (`array`) - Per Ssid Settings (List - Object)

Elements:
- min_bitrate
- band_operation_mode
- bands
- band_steering
- ssid_name (re...
          - **min_bitrate** (`string`) - Min Bitrate (String)
- Allowed values: 1, 2, 5.5, 6, 9, 11, 12, 18, 24, 36, 48, 54
            - Allowed: `1`, `2`, `5.5`, `6`, `9`, `11`, `12`, `18`, `24`, `36`, `48`, `54`
          - **band_operation_mode** (`string`) - Band Operation Mode (String)
- Allowed values: 2.4ghz, 5ghz, 6ghz, dual, multi
            - Allowed: `2.4ghz`, `5ghz`, `6ghz`, `dual`, `multi`
          - **bands** (`array`) - Bands (List - String)
          - **band_steering** (`boolean`) - Band Steering (Boolean)
          - **ssid_name** (`string`) **(required)** - Ssid Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **flex_radios** (`array`) - Flex Radios (List - Object)

Elements:
- model
- bands
          - **model** (`string`) - Model (String)
- Minimum length: 1
- Maximum length: 10
            - Length: 1 - 10
          - **bands** (`array`) - Bands (List - String)
        - **client_balancing** (`boolean`) - Client Balancing (Boolean)
      - **settings** (`object`) - Settings (Object)

Elements:
- upgrade_strategy
- led_lights_on
- meshing
- ipv6_bridge
- location_analytics
- named_vla...
        - **upgrade_strategy** (`string`) - Upgrade Strategy (String)
- Allowed values: minimizeClientDowntime, minimizeUpgradeTime
          - Allowed: `minimizeClientDowntime`, `minimizeUpgradeTime`
        - **led_lights_on** (`boolean`) - Led Lights On (Boolean)
        - **meshing** (`boolean`) - Meshing (Boolean)
        - **ipv6_bridge** (`boolean`) - IPv6 Bridge (Boolean)
        - **location_analytics** (`boolean`) - Location Analytics (Boolean)
        - **named_vlans_pool_dhcp_monitoring** (`object`) - Named Vlans Pool DHCP Monitoring (Object)

Elements:
- enabled
- duration
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **duration** (`integer`) - Duration (Integer)
- Minimum value: 1
- Maximum value: 60
            - Range: 1 - 60
      - **ssids** (`array`) - Ssids (List - Object)

Elements:
- name
- enabled
- auth_mode
- enterprise_admin_access
- encryption_mode
- psk
- wpa_en...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **auth_mode** (`string`) - Auth Mode (String)
- Allowed values: 8021x-entra, 8021x-google, 8021x-localradius, 8021x-meraki, 8021x-nac, 8021x-radius...
          - Allowed: `8021x-entra`, `8021x-google`, `8021x-localradius`, `8021x-meraki`, `8021x-nac`, `8021x-radius`, `ipsk-with-nac`, `ipsk-with-radius`, `ipsk-with-radius-easy-psk`, `ipsk-without-radius`, `open`, `open-enhanced`, `open-with-nac`, `open-with-radius`, `psk`
        - **enterprise_admin_access** (`string`) - Enterprise Admin Access (String)
- Allowed values: access disabled, access enabled
          - Allowed: `access disabled`, `access enabled`
        - **encryption_mode** (`string`) - Encryption Mode (String)
- Allowed values: open, wep, wpa, wpa-eap
          - Allowed: `open`, `wep`, `wpa`, `wpa-eap`
        - **psk** (`string`) - Psk (String)
- Minimum length: 1
- Maximum length: 64
          - Length: 1 - 64
        - **wpa_encryption_mode** (`string`) - Wpa Encryption Mode (String)
- Allowed values: WPA1 and WPA2, WPA1 only, WPA2 only, WPA3 192-bit Security, WPA3 Transiti...
          - Allowed: `WPA1 and WPA2`, `WPA1 only`, `WPA2 only`, `WPA3 192-bit Security`, `WPA3 Transition Mode`, `WPA3 only`
        - **dot11w** (`object`) - Dot11W (Object)

Elements:
- enabled
- required
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **required** (`boolean`) - Required (Boolean)
        - **dot11r** (`object`) - Dot11R (Object)

Elements:
- enabled
- adaptive
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **adaptive** (`boolean`) - Adaptive (Boolean)
        - **splash_page** (`string`) - Splash Page (String)
- Allowed values: Billing, Cisco ISE, Click-through splash page, Facebook Wi-Fi, Google Apps domain...
          - Allowed: `Billing`, `Cisco ISE`, `Click-through splash page`, `Facebook Wi-Fi`, `Google Apps domain`, `Google OAuth`, `Microsoft Entra ID`, `None`, `Password-protected with Active Directory`, `Password-protected with LDAP`, `Password-protected with Meraki RADIUS`, `Password-protected with custom RADIUS`, `SMS authentication`, `Sponsored guest`, `Systems Manager Sentry`
        - **splash_guest_sponsor_domains** (`array`) - Splash Guest Sponsor Domains (List - String)
        - **ldap** (`object`) - Ldap (Object)

Elements:
- servers
- credentials
- base_distinguished_name
- server_ca_certificate
          - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- port (required)
            - **host** (`string`) **(required)** - Host (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **port** (`integer`) **(required)** - Port (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **credentials** (`object`) - Credentials (Object)

Elements:
- distinguished_name
- password
            - **distinguished_name** (`string`) - Distinguished Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **password** (`string`) - Password (String)
- Minimum length: 5
- Maximum length: 64
              - Length: 5 - 64
          - **base_distinguished_name** (`string`) - Base Distinguished Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **server_ca_certificate** (`string`) - Server CA Certificate (String)
- Minimum length: 1
- Maximum length: 4096
            - Length: 1 - 4096
        - **active_directory** (`object`) - Active Directory (Object)

Elements:
- servers
- credentials
          - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- port
            - **host** (`string`) **(required)** - Host (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
              - Range: .. - 65535
          - **credentials** (`object`) - Credentials (Object)

Elements:
- logon_name
- password
            - **logon_name** (`string`) - Logon Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **password** (`string`) - Password (String)
- Minimum length: 5
- Maximum length: 64
              - Length: 5 - 64
        - **ip_assignment_mode** (`string`) - IP Assignment Mode (String)
- Allowed values: NAT mode, Bridge mode, Layer 3 roaming, Ethernet over GRE, Layer 3 roaming...
          - Allowed: `NAT mode`, `Bridge mode`, `Layer 3 roaming`, `Ethernet over GRE`, `Layer 3 roaming with a concentrator`, `VPN`
        - **use_vlan_tagging** (`boolean`) - Use Vlan Tagging (Boolean)
        - **disassociate_clients_on_vpn_failover** (`boolean`) - Disassociate Clients On VPN Failover (Boolean)
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **default_vlan_id** (`object`) - Default Vlan ID (Integer, String)
        - **ap_tags_and_vlan_ids** (`array`) - Ap Tags And Vlan Ids (List - Object)

Elements:
- tags
- vlan_id
          - **tags** (`array`) - Tags (List - String)
          - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **walled_garden_ranges** (`array`) - Walled Garden Ranges (List - String)
        - **gre** (`object`) - Gre (Object)

Elements:
- concentrator
- key
          - **concentrator** (`object`) - Concentrator (String, String)
          - **key** (`integer`) - Key (Integer)
- Maximum value: 4294967295
            - Range: .. - 4294967295
        - **min_bitrate** (`string`) - Min Bitrate (String)
- Allowed values: 1, 2, 5.5, 6, 9, 11, 12, 18, 24, 36, 48, 54
          - Allowed: `1`, `2`, `5.5`, `6`, `9`, `11`, `12`, `18`, `24`, `36`, `48`, `54`
        - **band_selection** (`string`) - Band Selection (String)
- Allowed values: Dual band operation, 5 GHz band only, Dual band operation with Band Steering
          - Allowed: `Dual band operation`, `5 GHz band only`, `Dual band operation with Band Steering`
        - **per_client_bandwidth_limit_up** (`integer`) - Per Client Bandwidth Limit Up (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
        - **per_client_bandwidth_limit_down** (`integer`) - Per Client Bandwidth Limit Down (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
        - **per_ssid_bandwidth_limit_up** (`integer`) - Per Ssid Bandwidth Limit Up (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
        - **per_ssid_bandwidth_limit_down** (`integer`) - Per Ssid Bandwidth Limit Down (Integer)
- Maximum value: 1000000
          - Range: .. - 1000000
        - **visible** (`boolean`) - Visible (Boolean)
        - **available_on_all_aps** (`boolean`) - Available On All Aps (Boolean)
        - **availability_tags** (`array`) - Availability Tags (List - String)
        - **dns_rewrite** (`object`) - DNS Rewrite (Object)

Elements:
- enabled
- dns_custom_nameservers
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
        - **speed_burst** (`boolean`) - Speed Burst (Boolean)
        - **named_vlans** (`object`) - Named Vlans (Object)

Elements:
- tagging
- radius_guest_vlan
          - **tagging** (`object`) - Tagging (Object)

Elements:
- enabled
- default_vlan_name
- by_ap_tags
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **default_vlan_name** (`string`) - Default Vlan Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **by_ap_tags** (`array`) - By Ap Tags (List - Object)

Elements:
- tags
- vlan_name
          - **radius_guest_vlan** (`object`) - Radius Guest Vlan (Object)

Elements:
- enabled
- name
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
        - **walled_garden** (`boolean`) - Walled Garden (Boolean)
        - **lan_isolation** (`boolean`) - Lan Isolation (Boolean)
        - **mandatory_dhcp** (`boolean`) - Mandatory DHCP (Boolean)
        - **adult_content_filtering** (`boolean`) - Adult Content Filtering (Boolean)
        - **concentrator_network_name** (`string`) - Concentrator Network Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **secondary_concentrator_network_name** (`string`) - Secondary Concentrator Network Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **ssid_number** (`string`) - Ssid Number (String)
- Allowed values: 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14
          - Allowed: `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`, `14`
        - **oauth_allowed_domains** (`array`) - Oauth Allowed Domains (List - String)
        - **bonjour_forwarding** (`object`) - Bonjour Forwarding (Object)

Elements:
- enabled
- rules
- exception
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **rules** (`array`) - Rules (List - Object)

Elements:
- description
- vlan_id (required)
- services (required)
            - **description** (`string`) - Description (String)
- Minimum length: 1
- Maximum length: 1024
              - Length: 1 - 1024
            - **vlan_id** (`object`) **(required)** - Vlan ID (Integer, String)
            - **services** (`array`) **(required)** - Services (List - String)
          - **exception** (`boolean`) - Exception (Boolean)
        - **device_type_group_policies** (`object`) - Device Type Group Policies (Object)

Elements:
- enabled
- device_type_policies
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **device_type_policies** (`array`) - Device Type Policies (List - Object)

Elements:
- device_type (required)
- device_policy (required)
- group_policy_name
            - **device_type** (`string`) **(required)** - Device Type (String)
- Allowed values: Android, B&N Nook, BlackBerry, Chrome OS, Mac OS X, Other OS, Windows, Windows Ph...
              - Allowed: `Android`, `B&N Nook`, `BlackBerry`, `Chrome OS`, `Mac OS X`, `Other OS`, `Windows`, `Windows Phone`, `iPad`, `iPhone`, `iPod`
            - **device_policy** (`string`) **(required)** - Device Policy (String)
- Allowed values: Allowed, Blocked, Group policy
              - Allowed: `Allowed`, `Blocked`, `Group policy`
            - **group_policy_name** (`string`) - Group Policy Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
        - **eap_override** (`object`) - EAP Override (Object)

Elements:
- timeout
- identity
- max_retries
- eapol_key
          - **timeout** (`integer`) - Timeout (Integer)
- Minimum value: 1
- Maximum value: 600
            - Range: 1 - 600
          - **identity** (`object`) - Identity (Object)

Elements:
- retries
- timeout
            - **retries** (`integer`) - Retries (Integer)
- Minimum value: 1
- Maximum value: 5
              - Range: 1 - 5
            - **timeout** (`integer`) - Timeout (Integer)
- Minimum value: 1
- Maximum value: 600
              - Range: 1 - 600
          - **max_retries** (`integer`) - Max Retries (Integer)
- Minimum value: 1
- Maximum value: 5
            - Range: 1 - 5
          - **eapol_key** (`object`) - Eapol Key (Object)

Elements:
- retries
- timeout_in_ms
            - **retries** (`integer`) - Retries (Integer)
- Minimum value: 1
- Maximum value: 5
              - Range: 1 - 5
            - **timeout_in_ms** (`integer`) - Timeout In MS (Integer)
- Minimum value: 1
- Maximum value: 5000
              - Range: 1 - 5000
        - **firewall_l3_firewall_rules** (`object`) - Firewall L3 Firewall Rules (Object)

Elements:
- rules
- allow_lan_access
          - **rules** (`array`) - Rules (List - Object)

Elements:
- comment
- policy (required)
- protocol (required)
- destination_port
- destination_ci...
            - **comment** (`string`) - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **policy** (`string`) **(required)** - Policy (String)
- Allowed values: allow, deny
              - Allowed: `allow`, `deny`
            - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: any, icmp, icmp6, tcp, udp
              - Allowed: `any`, `icmp`, `icmp6`, `tcp`, `udp`
            - **destination_port** (`object`) - Destination Port (Integer, String)
            - **destination_cidr** (`string`) - Destination Cidr (String)
              - Pattern: `^(?i:any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?)(,(any|(\d{1,3}\.){3}\d{1,3}(\/\d{1,2})?))*$`
            - **ip_version** (`string`) - IP Version (String)
- Allowed values: any, ipv4, ipv6
              - Allowed: `any`, `ipv4`, `ipv6`
          - **allow_lan_access** (`boolean`) - Allow Lan Access (Boolean)
        - **firewall_l7_firewall_rules** (`array`) - Firewall L7 Firewall Rules (List - Object)

Elements:
- policy
- type
- value
          - **policy** (`string`) - Policy (String)
- Allowed values: deny
            - Allowed: `deny`
          - **type** (`string`) - Type (String)
- Allowed values: application, applicationCategory, host, ipRange, port
            - Allowed: `application`, `applicationCategory`, `host`, `ipRange`, `port`
          - **value** (`string`) - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **hotspot20** (`object`) - Hotspot20 (Object)

Elements:
- enabled
- operator
- venue
- network_access_type
- domains
- roam_consort_ois
- mcc_mncs...
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **operator** (`string`) - Operator (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **venue** (`object`) - Venue (Object)

Elements:
- name
- type
            - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **type** (`string`) - Type (String)
- Allowed values: Airplane, Alcohol and Drug Rehabilitation Center, Amphitheater, Amusement Park, Arena, A...
              - Allowed: `Airplane`, `Alcohol and Drug Rehabilitation Center`, `Amphitheater`, `Amusement Park`, `Arena`, `Attorney Office`, `Automobile or Truck`, `Automotive Service Station`, `Bank`, `Bar`, `Boarding House`, `Bus`, `Bus Stop`, `City Park`, `Coffee Shop`, `... +51 more`
          - **network_access_type** (`string`) - Network Access Type (String)
- Allowed values: Chargeable public network, Emergency services only network, Free public n...
            - Allowed: `Chargeable public network`, `Emergency services only network`, `Free public network`, `Personal device network`, `Private network`, `Private network with guest access`, `Test or experimental`, `Wildcard`
          - **domains** (`array`) - Domains (List - String)
          - **roam_consort_ois** (`array`) - Roam Consort Ois (List - String)
          - **mcc_mncs** (`array`) - Mcc Mncs (List - Object)

Elements:
- mcc
- mnc
            - **mcc** (`string`) - Mcc (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **mnc** (`string`) - Mnc (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **nai_realms** (`array`) - Nai Realms (List - Object)

Elements:
- format
- realm
- methods
            - **format** (`string`) - Format (String)
- Allowed values: 0, 1
              - Allowed: `0`, `1`
            - **realm** (`string`) - Realm (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **methods** (`array`) - Methods (List - Object)

Elements:
- id
- authentication_types
        - **identity_psks** (`array`) - Identity Psks (List - Object)

Elements:
- name
- passphrase
- expires_at
- group_policy_name
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **passphrase** (`string`) - Passphrase (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **expires_at** (`string`) - Expires At (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **group_policy_name** (`string`) - Group Policy Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **unavailability_schedules** (`object`) - Unavailability Schedules (Object)

Elements:
- enabled
- ranges
- ranges_in_seconds
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **ranges** (`array`) - Ranges (List - Object)

Elements:
- start_day (required)
- start_time (required)
- end_day (required)
- end_time (requir...
            - **start_day** (`string`) **(required)** - Start Day (String)
- Allowed values: Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday
              - Allowed: `Sunday`, `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`
            - **start_time** (`string`) **(required)** - Start Time (String)
              - Pattern: `^([01]?[0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]$`
            - **end_day** (`string`) **(required)** - End Day (String)
- Allowed values: Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday
              - Allowed: `Sunday`, `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`, `Saturday`
            - **end_time** (`string`) **(required)** - End Time (String)
              - Pattern: `^([01]?[0-9]|2[0-3]):[0-5][0-9]:[0-5][0-9]$`
          - **ranges_in_seconds** (`array`) - Ranges In Seconds (List - Object)

Elements:
- start (required)
- end (required)
            - **start** (`integer`) **(required)** - Start (Integer)
- Maximum value: 604800
              - Range: .. - 604800
            - **end** (`integer`) **(required)** - End (Integer)
- Maximum value: 604800
              - Range: .. - 604800
        - **splash_settings** (`object`) - Splash Settings (Object)

Elements:
- splash_url
- use_splash_url
- splash_timeout
- redirect_url
- use_redirect_url
- w...
          - **splash_url** (`string`) - Splash Url (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **use_splash_url** (`boolean`) - Use Splash Url (Boolean)
          - **splash_timeout** (`integer`) - Splash Timeout (Integer)
- Minimum value: 1
- Maximum value: 86400
            - Range: 1 - 86400
          - **redirect_url** (`string`) - Redirect Url (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **use_redirect_url** (`boolean`) - Use Redirect Url (Boolean)
          - **welcome_message** (`string`) - Welcome Message (String)
- Minimum length: 1
- Maximum length: 4096
            - Length: 1 - 4096
          - **splash_logo** (`object`) - Splash Logo (Object)

Elements:
- md5
- extension
- image
            - **md5** (`string`) - MD5 (String)
- Minimum length: 1
- Maximum length: 4096
              - Length: 1 - 4096
            - **extension** (`string`) - Extension (String)
- Minimum length: 1
- Maximum length: 10
              - Length: 1 - 10
            - **image** (`object`) - Image (Object)

Elements:
- format
- contents
          - **splash_image** (`object`) - Splash Image (Object)

Elements:
- md5
- extension
- image
            - **md5** (`string`) - MD5 (String)
- Minimum length: 1
- Maximum length: 4096
              - Length: 1 - 4096
            - **extension** (`string`) - Extension (String)
- Minimum length: 1
- Maximum length: 10
              - Length: 1 - 10
            - **image** (`object`) - Image (Object)

Elements:
- format
- contents
          - **splash_prepaid_front** (`object`) - Splash Prepaid Front (Object)

Elements:
- md5
- extension
- image
            - **md5** (`string`) - MD5 (String)
- Minimum length: 1
- Maximum length: 4096
              - Length: 1 - 4096
            - **extension** (`string`) - Extension (String)
- Minimum length: 1
- Maximum length: 10
              - Length: 1 - 10
            - **image** (`object`) - Image (Object)

Elements:
- format
- contents
          - **block_all_traffic_before_sign_on** (`boolean`) - Block All Traffic Before Sign On (Boolean)
          - **controller_disconnection_behavior** (`string`) - Controller Disconnection Behavior (String)
- Allowed values: default, open, restricted
            - Allowed: `default`, `open`, `restricted`
          - **allow_simultaneous_logins** (`boolean`) - Allow Simultaneous Logins (Boolean)
          - **guest_sponsorship** (`object`) - Guest Sponsorship (Object)

Elements:
- duration_in_minutes
- guest_can_request_timeframe
            - **duration_in_minutes** (`integer`) - Duration In Minutes (Integer)
- Minimum value: 1
- Maximum value: 60480
              - Range: 1 - 60480
            - **guest_can_request_timeframe** (`boolean`) - Guest Can Request Timeframe (Boolean)
          - **billing** (`object`) - Billing (Object)

Elements:
- free_access
- reply_to_email_address
- prepaid_access_fast_login
            - **free_access** (`object`) - Free Access (Object)

Elements:
- enabled
- duration_in_minutes
            - **reply_to_email_address** (`string`) - Reply To Email Address (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **prepaid_access_fast_login** (`boolean`) - Prepaid Access Fast Login (Boolean)
          - **sentry_enrollment** (`object`) - Sentry Enrollment (Object)

Elements:
- systems_manager_network
- strength
- enforced_systems
            - **systems_manager_network** (`string`) - Systems Manager Network (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **strength** (`string`) - Strength (String)
- Allowed values: click-through, focused, strict
              - Allowed: `click-through`, `focused`, `strict`
            - **enforced_systems** (`array`) - Enforced Systems (List - String)
          - **self_registration** (`object`) - Self Registration (Object)

Elements:
- enabled
- authorization_type
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **authorization_type** (`string`) - Authorization Type (String)
- Allowed values: admin, auto, self_email
              - Allowed: `admin`, `auto`, `self_email`
          - **theme_name** (`string`) - Theme Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **traffic_shaping_rules** (`object`) - Traffic Shaping Rules (Object)

Elements:
- rules
- traffic_shaping
- default_rules
          - **rules** (`array`) - Rules (List - Object)

Elements:
- definitions (required)
- per_client_bandwidth_limits
- dscp_tag_value
- pcp_tag_value
            - **definitions** (`array`) **(required)** - Definitions (List - Object)

Elements:
- type (required)
- value (required)
            - **per_client_bandwidth_limits** (`object`) - Per Client Bandwidth Limits (Object)

Elements:
- settings
- bandwidth_limits
            - **dscp_tag_value** (`integer`) - DSCP Tag Value (Integer)
- Maximum value: 63
              - Range: .. - 63
            - **pcp_tag_value** (`integer`) - Pcp Tag Value (Integer)
- Maximum value: 7
              - Range: .. - 7
          - **traffic_shaping** (`boolean`) - Traffic Shaping (Boolean)
          - **default_rules** (`boolean`) - Default Rules (Boolean)
        - **vpn** (`object`) - VPN (Object)

Elements:
- concentrator
- split_tunnel
- failover
          - **concentrator** (`object`) - Concentrator (Object)

Elements:
- network_id
- vlan_id
            - **network_id** (`string`) - Network ID (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **vlan_id** (`object`) - Vlan ID (Integer, String)
          - **split_tunnel** (`object`) - Split Tunnel (Object)

Elements:
- enabled
- rules
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **rules** (`array`) - Rules (List - Object)

Elements:
- protocol
- policy (required)
- comment
- destination_cidr
- destination_port
          - **failover** (`object`) - Failover (Object)

Elements:
- request_ip
- heartbeat_interval
- idle_timeout
            - **request_ip** (`string`) - Request IP (String)
- IPv4 or IPv6 address
            - **heartbeat_interval** (`integer`) - Heartbeat Interval (Integer)
- Minimum value: 1
- Maximum value: 360
              - Range: 1 - 360
            - **idle_timeout** (`integer`) - Idle Timeout (Integer)
- Minimum value: 1
- Maximum value: 360
              - Range: 1 - 360
        - **radius** (`object`) - Radius (Object)

Elements:
- local_radius
- servers
- called_station_id
- authentication_nas_id
- server_timeout
- serve...
          - **local_radius** (`object`) - Local Radius (Object)

Elements:
- cache_timeout
- password_authentication
- certificate_authentication
            - **cache_timeout** (`integer`) - Cache Timeout (Integer)
- Minimum value: 1
- Maximum value: 86400
              - Range: 1 - 86400
            - **password_authentication** (`boolean`) - Password Authentication (Boolean)
            - **certificate_authentication** (`object`) - Certificate Authentication (Object)

Elements:
- enabled
- use_ldap
- use_ocsp
- ocsp_responder_url
- client_root_ca_cer...
          - **servers** (`array`) - Servers (List - Object)

Elements:
- host (required)
- port
- secret
- open_roaming_certificate_id
- ca_certificate
- ra...
            - **host** (`string`) **(required)** - Host (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **secret** (`string`) - Secret (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **open_roaming_certificate_id** (`integer`) - Open Roaming Certificate ID (Integer)
- Minimum value: 1
- Maximum value: 65535
              - Range: 1 - 65535
            - **ca_certificate** (`string`) - CA Certificate (String)
- Minimum length: 1
- Maximum length: 4096
              - Length: 1 - 4096
            - **radsec** (`boolean`) - Radsec (Boolean)
          - **called_station_id** (`string`) - Called Station ID (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **authentication_nas_id** (`string`) - Authentication Nas ID (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **server_timeout** (`integer`) - Server Timeout (Integer)
- Minimum value: 1
- Maximum value: 10
            - Range: 1 - 10
          - **server_attempts_limit** (`integer`) - Server Attempts Limit (Integer)
- Minimum value: 1
- Maximum value: 5
            - Range: 1 - 5
          - **radsec_tls_tunnel_timeout** (`integer`) - Radsec TLS Tunnel Timeout (Integer)
- Minimum value: 1
- Maximum value: 32767
            - Range: 1 - 32767
          - **failover_policy** (`string`) - Failover Policy (String)
- Allowed values: Allow access, Deny access
            - Allowed: `Allow access`, `Deny access`
          - **load_balancing_policy** (`string`) - Load Balancing Policy (String)
- Allowed values: Round robin, Strict priority order
            - Allowed: `Round robin`, `Strict priority order`
          - **accounting_servers** (`array`) - Accounting Servers (List - Object)

Elements:
- host (required)
- port
- secret
- ca_certificate
- radsec
            - **host** (`string`) **(required)** - Host (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **port** (`integer`) - Port (Integer)
- Maximum value: 65535
              - Range: .. - 65535
            - **secret** (`string`) - Secret (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **ca_certificate** (`string`) - CA Certificate (String)
- Minimum length: 1
- Maximum length: 4096
              - Length: 1 - 4096
            - **radsec** (`boolean`) - Radsec (Boolean)
          - **accounting_interim_interval** (`integer`) - Accounting Interim Interval (Integer)
- Maximum value: 32767
            - Range: .. - 32767
          - **attribute_for_group_policies** (`string`) - Attribute For Group Policies (String)
- Allowed values: Airespace-ACL-Name, Aruba-User-Role, Filter-Id, Reply-Message
            - Allowed: `Airespace-ACL-Name`, `Aruba-User-Role`, `Filter-Id`, `Reply-Message`
          - **override** (`boolean`) - Override (Boolean)
          - **guest_vlan_id** (`object`) - Guest Vlan ID (Integer, String)
          - **proxy** (`boolean`) - Proxy (Boolean)
          - **testing** (`boolean`) - Testing (Boolean)
          - **fallback** (`boolean`) - Fallback (Boolean)
          - **coa** (`boolean`) - Coa (Boolean)
          - **accounting** (`boolean`) - Accounting (Boolean)
          - **guest_vlan** (`boolean`) - Guest Vlan (Boolean)
    - **devices** (`array`) - Devices (List - Object)

Elements:
- serial
- name
- templates
- variables
- tags
- lat
- lng
- address
- notes
- move_m...
      - **serial** (`string`) - Serial (String)
        - Pattern: `^[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$`
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **templates** (`array`) - Templates (List - String)
      - **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
      - **tags** (`array`) - Tags (List - String)
      - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
        - Range: -90 - 90
      - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
        - Range: -180 - 180
      - **address** (`string`) - Address (String)
- Minimum length: 1
- Maximum length: 1024
        - Length: 1 - 1024
      - **notes** (`string`) - Notes (String)
- Minimum length: 1
- Maximum length: 1024
        - Length: 1 - 1024
      - **move_map_marker** (`boolean`) - Move Map Marker (Boolean)
      - **floor_plan_name** (`string`) - Floor Plan Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **switch_profile_name** (`string`) - Switch Profile Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **sensor_commands** (`string`) - Sensor Commands (String)
- Allowed values: enableDownstreamPower, disableDownstreamPower, cycleDownstreamPower, refreshD...
        - Allowed: `enableDownstreamPower`, `disableDownstreamPower`, `cycleDownstreamPower`, `refreshData`
      - **sensor_relationships** (`array`) - Sensor Relationships (List - String)
      - **template_name** (`string`) - Template Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **appliance** (`object`) - Appliance (Object)

Elements:
- name
- vmx_authentication_token
- radio_settings
- uplinks_settings
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **vmx_authentication_token** (`object`) - Vmx Authentication Token (String, String)
        - **radio_settings** (`object`) - Radio Settings (Object)

Elements:
- two_four_ghz_settings
- five_ghz_settings
- rf_profile_name
          - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- channel
- target_power
            - **channel** (`integer`) - Channel (Integer)
- Allowed values: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13
              - Allowed: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`
            - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
              - Range: 2 - 30
          - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- channel
- channel_width
- target_power
            - **channel** (`integer`) - Channel (Integer)
- Allowed values: 36, 40, 44, 48, 52, 56, 60, 64, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 14...
              - Allowed: `36`, `40`, `44`, `48`, `52`, `56`, `60`, `64`, `100`, `104`, `108`, `112`, `116`, `120`, `124`, `... +10 more`
            - **channel_width** (`integer`) - Channel Width (Integer)
- Allowed values: 0, 20, 40, 80, 160
              - Allowed: `0`, `20`, `40`, `80`, `160`
            - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
              - Range: 2 - 30
          - **rf_profile_name** (`string`) - Rf Profile Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **uplinks_settings** (`object`) - Uplinks Settings (Object)

Elements:
- wan1
- wan2
          - **wan1** (`object`) - Wan1 (Object)

Elements:
- enabled
- vlan_tagging
- svis
- pppoe
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **vlan_tagging** (`object`) - Vlan Tagging (Object)

Elements:
- enabled
- vlan_id
            - **svis** (`object`) - Svis (Object)

Elements:
- ipv4
- ipv6
            - **pppoe** (`object`) - Pppoe (Object)

Elements:
- enabled
- authentication
          - **wan2** (`object`) - Wan2 (Object)

Elements:
- enabled
- vlan_tagging
- svis
- pppoe
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **vlan_tagging** (`object`) - Vlan Tagging (Object)

Elements:
- enabled
- vlan_id
            - **svis** (`object`) - Svis (Object)

Elements:
- ipv4
- ipv6
            - **pppoe** (`object`) - Pppoe (Object)

Elements:
- enabled
- authentication
      - **cellular_sims** (`object`) - Cellular Sims (Object)

Elements:
- sims
- sim_ordering
- sim_failover
        - **sims** (`array`) - Sims (List - Object)

Elements:
- slot
- is_primary
- apns
- sim_order
          - **slot** (`string`) - Slot (String)
- Allowed values: sim1, sim2, sim3
            - Allowed: `sim1`, `sim2`, `sim3`
          - **is_primary** (`boolean`) - Is Primary (Boolean)
          - **apns** (`array`) - Apns (List - Object)

Elements:
- name (required)
- allowed_ip_types (required)
- authentication
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **allowed_ip_types** (`array`) **(required)** - Allowed IP Types (List - String)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- username
- password
          - **sim_order** (`integer`) - Sim Order (Integer)
- Minimum value: 1
- Maximum value: 3
            - Range: 1 - 3
        - **sim_ordering** (`array`) - Sim Ordering (List - String)
        - **sim_failover** (`object`) - Sim Failover (Object)

Elements:
- enabled
- timeout
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **timeout** (`integer`) - Timeout (Integer)
- Minimum value: 1
- Maximum value: 600
            - Range: 1 - 600
      - **cellular_gateway** (`object`) - Cellular Gateway (Object)

Elements:
- name
- lan
- port_forwarding_rules
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **lan** (`object`) - Lan (Object)

Elements:
- reserved_ip_ranges
- fixed_ip_assignments
          - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
            - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
            - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
            - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name
- ip (required)
- mac (required)
            - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
            - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
              - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
        - **port_forwarding_rules** (`array`) - Port Forwarding Rules (List - Object)

Elements:
- name
- lan_ip (required)
- public_port
- local_port
- allowed_ips
- p...
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **lan_ip** (`string`) **(required)** - Lan IP (String)
- IPv4 or IPv6 address
          - **public_port** (`object`) - Public Port (Integer, String)
          - **local_port** (`object`) - Local Port (Integer, String)
          - **allowed_ips** (`array`) - Allowed IPs (List - String)
          - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TCP, UDP, tcp, udp
            - Allowed: `TCP`, `UDP`, `tcp`, `udp`
          - **access** (`string`) **(required)** - Access (String)
- Allowed values: Any, ANY, any, Restricted, restricted, RESTRICTED
            - Allowed: `Any`, `ANY`, `any`, `Restricted`, `restricted`, `RESTRICTED`
      - **management_interface** (`object`) - Management Interface (Object)

Elements:
- wan1
- wan2
- lan_ip
        - **wan1** (`object`) - Wan1 (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
- wa...
          - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
          - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
          - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
          - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
            - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
          - **static_dns** (`array`) - Static DNS (List - String)
          - **vlan** (`object`) - Vlan (Integer, String)
          - **wan** (`string`) - WAN (String)
- Allowed values: disabled, enabled, not configured
            - Allowed: `disabled`, `enabled`, `not configured`
        - **wan2** (`object`) - Wan2 (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
- wa...
          - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
          - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
          - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
          - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
            - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
          - **static_dns** (`array`) - Static DNS (List - String)
          - **vlan** (`object`) - Vlan (Integer, String)
          - **wan** (`string`) - WAN (String)
- Allowed values: disabled, enabled, not configured
            - Allowed: `disabled`, `enabled`, `not configured`
        - **lan_ip** (`object`) - Lan IP (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
          - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
          - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
          - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
          - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
            - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
          - **static_dns** (`array`) - Static DNS (List - String)
          - **vlan** (`object`) - Vlan (Integer, String)
      - **switch** (`object`) - Switch (Object)

Elements:
- name
- ports
- routing_interfaces_dhcp
- routing_static_routes
- warm_spare
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **ports** (`array`) - Ports (List - Object)

Elements:
- name
- tags
- enabled
- type
- vlan
- vlan_name
- voice_vlan
- voice_vlan_name
- allo...
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **tags** (`array`) - Tags (List - String)
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **type** (`string`) - Type (String)
- Allowed values: access, routed, stack, trunk
            - Allowed: `access`, `routed`, `stack`, `trunk`
          - **vlan** (`object`) - Vlan (Integer, String)
          - **vlan_name** (`string`) - Vlan Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **voice_vlan** (`object`) - Voice Vlan (Integer, String)
          - **voice_vlan_name** (`string`) - Voice Vlan Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **allowed_vlans** (`object`) - Allowed Vlans (Integer, String)
          - **stp_guard** (`string`) - Stp Guard (String)
- Allowed values: bpdu guard, disabled, loop guard, root guard
            - Allowed: `bpdu guard`, `disabled`, `loop guard`, `root guard`
          - **link_negotiation** (`string`) - Link Negotiation (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **udld** (`string`) - Udld (String)
- Allowed values: Alert only, Enforce
            - Allowed: `Alert only`, `Enforce`
          - **access_policy_type** (`string`) - Access Policy Type (String)
- Allowed values: Custom access policy, MAC allow list, Open, Sticky MAC allow list
            - Allowed: `Custom access policy`, `MAC allow list`, `Open`, `Sticky MAC allow list`
          - **mac_allow_list** (`array`) - MAC Allow List (List - String)
          - **sticky_mac_allow_list** (`array`) - Sticky MAC Allow List (List - String)
          - **sticky_mac_allow_list_limit** (`integer`) - Sticky MAC Allow List Limit (Integer)
- Minimum value: 1
- Maximum value: 10
            - Range: 1 - 10
          - **peer_sgt_capable** (`boolean`) - Peer SGT Capable (Boolean)
          - **dai_trusted** (`boolean`) - Dai Trusted (Boolean)
          - **profile** (`object`) - Profile (Object)

Elements:
- enabled
- iname
- name
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **iname** (`string`) - Iname (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **dot3az** (`boolean`) - Dot3Az (Boolean)
          - **poe** (`boolean`) - Poe (Boolean)
          - **isolation** (`boolean`) - Isolation (Boolean)
          - **rstp** (`boolean`) - Rstp (Boolean)
          - **storm_control** (`boolean`) - Storm Control (Boolean)
          - **flexible_stacking** (`boolean`) - Flexible Stacking (Boolean)
          - **port_id_ranges** (`array`) - Port ID Ranges (List - Object)

Elements:
- slot
- module
- from (required)
- to (required)
            - **slot** (`integer`) - Slot (Integer)
            - **module** (`string`) - Module (String)
            - **from** (`object`) **(required)** - From (Integer, String)
            - **to** (`object`) **(required)** - To (Integer, String)
          - **port_schedule_name** (`string`) - Port Schedule Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **access_policy_name** (`string`) - Access Policy Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **adaptive_policy_group_name** (`string`) - Adaptive Policy Group Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **routing_interfaces_dhcp** (`object`) - Routing Interfaces DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_opti...
          - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
            - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
          - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
          - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
            - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
          - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
            - Allowed: `custom`, `googlePublicDns`, `openDns`
          - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
          - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
          - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
            - **code** (`string`) **(required)** - Code (String)
              - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
              - Allowed: `hex`, `integer`, `ip`, `text`
            - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
            - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
            - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
            - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
              - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **boot_options** (`boolean`) - Boot Options (Boolean)
        - **routing_static_routes** (`array`) - Routing Static Routes (List - Object)

Elements:
- name
- subnet
- next_hop_ip
- advertise_via_ospf
- prefer_over_ospf_r...
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **subnet** (`string`) - Subnet (String)
            - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
          - **next_hop_ip** (`string`) - Next Hop IP (String)
- IPv4 or IPv6 address
          - **advertise_via_ospf** (`boolean`) - Advertise Via OSPF (Boolean)
          - **prefer_over_ospf_routes** (`boolean`) - Prefer Over OSPF Routes (Boolean)
          - **management_next_hop** (`string`) - Management Next Hop (String)
- IPv4 or IPv6 address
        - **warm_spare** (`object`) - Warm Spare (Object)

Elements:
- enabled (required)
- spare_device
          - **enabled** (`boolean`) **(required)** - Enabled (Boolean)
          - **spare_device** (`string`) - Spare Device (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
      - **switch_routing_interfaces** (`array`) - Switch Routing Interfaces (List - Object)

Elements:
- name
- subnet
- interface_ip
- multicast_routing
- vlan_id
- defa...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **interface_ip** (`string`) - Interface IP (String)
- IPv4 or IPv6 address
        - **multicast_routing** (`string`) - Multicast Routing (String)
- Allowed values: IGMP snooping querier, disabled, enabled
          - Allowed: `IGMP snooping querier`, `disabled`, `enabled`
        - **vlan_id** (`object`) - Vlan ID (Integer, String)
        - **default_gateway** (`string`) - Default Gateway (String)
- IPv4 or IPv6 address
        - **static_v4_dns1** (`string`) - Static V4 Dns1 (String)
- IPv4 or IPv6 address
        - **static_v4_dns2** (`string`) - Static V4 Dns2 (String)
- IPv4 or IPv6 address
        - **uplink_v4** (`boolean`) - Uplink V4 (Boolean)
        - **uplink_v6** (`boolean`) - Uplink V6 (Boolean)
        - **ospf_settings** (`object`) - OSPF Settings (Object)

Elements:
- area
- cost
- is_passive
          - **area** (`object`) - Area (String, String, Integer)
          - **cost** (`integer`) - Cost (Integer)
- Minimum value: 1
- Maximum value: 65535
            - Range: 1 - 65535
          - **is_passive** (`boolean`) - Is Passive (Boolean)
        - **ipv6** (`object`) - IPv6 (Object)

Elements:
- assignment_mode
- prefix
- address
- gateway
- static_v6_dns1
- static_v6_dns2
          - **assignment_mode** (`string`) - Assignment Mode (String)
- Allowed values: eui-64, static
            - Allowed: `eui-64`, `static`
          - **prefix** (`string`) - Prefix (String)
- IPv4 or IPv6 address
          - **address** (`string`) - Address (String)
- IPv4 or IPv6 address
          - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
          - **static_v6_dns1** (`string`) - Static V6 Dns1 (String)
- IPv4 or IPv6 address
          - **static_v6_dns2** (`string`) - Static V6 Dns2 (String)
- IPv4 or IPv6 address
        - **dhcp** (`object`) - DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_option
- dns_custom_nam...
          - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
            - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
          - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
          - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
            - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
          - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
            - Allowed: `custom`, `googlePublicDns`, `openDns`
          - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
          - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
          - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
            - **code** (`string`) **(required)** - Code (String)
              - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
            - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
              - Allowed: `hex`, `integer`, `ip`, `text`
            - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
            - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
            - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
            - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
          - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
            - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
              - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
            - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **boot_options** (`boolean`) - Boot Options (Boolean)
      - **wireless** (`object`) - Wireless (Object)

Elements:
- name
- alternate_management_interface_ipv6
- bluetooth_settings
- electronic_shelf_label
...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **alternate_management_interface_ipv6** (`object`) - Alternate Management Interface IPv6 (Object)

Elements:
- protocol
- assignment_mode
- address
- gateway
- prefix
- name...
          - **protocol** (`string`) - Protocol (String)
- Allowed values: ipv4, ipv6
            - Allowed: `ipv4`, `ipv6`
          - **assignment_mode** (`string`) - Assignment Mode (String)
- Allowed values: dynamic, static
            - Allowed: `dynamic`, `static`
          - **address** (`string`) - Address (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
          - **prefix** (`string`) - Prefix (String)
- Minimum length: 1
- Maximum length: 1024
            - Length: 1 - 1024
          - **nameservers** (`array`) - Nameservers (List - String)
        - **bluetooth_settings** (`object`) - Bluetooth Settings (Object)

Elements:
- uuid
- major
- minor
          - **uuid** (`string`) - Uuid (String)
            - Pattern: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{3,4}-[0-9a-fA-F]{12}$`
          - **major** (`integer`) - Major (Integer)
- Maximum value: 31
            - Range: .. - 31
          - **minor** (`integer`) - Minor (Integer)
- Maximum value: 125
            - Range: .. - 125
        - **electronic_shelf_label** (`object`) - Electronic Shelf Label (Object)

Elements:
- channel
- enabled
          - **channel** (`string`) - Channel (String)
          - **enabled** (`boolean`) - Enabled (Boolean)
        - **radio_settings** (`object`) - Radio Settings (Object)

Elements:
- two_four_ghz_settings
- five_ghz_settings
- rf_profile_name
          - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- channel
- target_power
            - **channel** (`integer`) - Channel (Integer)
- Allowed values: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13
              - Allowed: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`
            - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
              - Range: 2 - 30
          - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- channel
- channel_width
- target_power
            - **channel** (`integer`) - Channel (Integer)
- Allowed values: 36, 40, 44, 48, 52, 56, 60, 64, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 14...
              - Allowed: `36`, `40`, `44`, `48`, `52`, `56`, `60`, `64`, `100`, `104`, `108`, `112`, `116`, `120`, `124`, `... +10 more`
            - **channel_width** (`integer`) - Channel Width (Integer)
- Allowed values: 0, 20, 40, 80, 160
              - Allowed: `0`, `20`, `40`, `80`, `160`
            - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
              - Range: 2 - 30
          - **rf_profile_name** (`string`) - Rf Profile Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
- **devices** (`array`) - Devices (List - Object)

Elements:
- name (required)
- type (required)
- file
- configuration
  - **name** (`string`) **(required)** - Name (String)
  - **type** (`string`) **(required)** - Type (String)
- Allowed values: model, file
    - Allowed: `model`, `file`
  - **file** (`string`) - File (String)
  - **configuration** (`object`) - Configuration (Object)

Elements:
- serial
- name
- templates
- variables
- tags
- lat
- lng
- address
- notes
- move_ma...
    - **serial** (`string`) - Serial (String)
      - Pattern: `^[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$`
    - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **templates** (`array`) - Templates (List - String)
    - **variables** (`object`) - Variables (Object)
- Map (key-value pairs)
    - **tags** (`array`) - Tags (List - String)
    - **lat** (`number`) - Lat (Number)
- Minimum value: -90
- Maximum value: 90
      - Range: -90 - 90
    - **lng** (`number`) - Lng (Number)
- Minimum value: -180
- Maximum value: 180
      - Range: -180 - 180
    - **address** (`string`) - Address (String)
- Minimum length: 1
- Maximum length: 1024
      - Length: 1 - 1024
    - **notes** (`string`) - Notes (String)
- Minimum length: 1
- Maximum length: 1024
      - Length: 1 - 1024
    - **move_map_marker** (`boolean`) - Move Map Marker (Boolean)
    - **floor_plan_name** (`string`) - Floor Plan Name (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **switch_profile_name** (`string`) - Switch Profile Name (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **sensor_commands** (`string`) - Sensor Commands (String)
- Allowed values: enableDownstreamPower, disableDownstreamPower, cycleDownstreamPower, refreshD...
      - Allowed: `enableDownstreamPower`, `disableDownstreamPower`, `cycleDownstreamPower`, `refreshData`
    - **sensor_relationships** (`array`) - Sensor Relationships (List - String)
    - **template_name** (`string`) - Template Name (String)
- Minimum length: 1
- Maximum length: 127
      - Length: 1 - 127
    - **appliance** (`object`) - Appliance (Object)

Elements:
- name
- vmx_authentication_token
- radio_settings
- uplinks_settings
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **vmx_authentication_token** (`object`) - Vmx Authentication Token (String, String)
      - **radio_settings** (`object`) - Radio Settings (Object)

Elements:
- two_four_ghz_settings
- five_ghz_settings
- rf_profile_name
        - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- channel
- target_power
          - **channel** (`integer`) - Channel (Integer)
- Allowed values: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13
            - Allowed: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`
          - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
        - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- channel
- channel_width
- target_power
          - **channel** (`integer`) - Channel (Integer)
- Allowed values: 36, 40, 44, 48, 52, 56, 60, 64, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 14...
            - Allowed: `36`, `40`, `44`, `48`, `52`, `56`, `60`, `64`, `100`, `104`, `108`, `112`, `116`, `120`, `124`, `... +10 more`
          - **channel_width** (`integer`) - Channel Width (Integer)
- Allowed values: 0, 20, 40, 80, 160
            - Allowed: `0`, `20`, `40`, `80`, `160`
          - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
        - **rf_profile_name** (`string`) - Rf Profile Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **uplinks_settings** (`object`) - Uplinks Settings (Object)

Elements:
- wan1
- wan2
        - **wan1** (`object`) - Wan1 (Object)

Elements:
- enabled
- vlan_tagging
- svis
- pppoe
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **vlan_tagging** (`object`) - Vlan Tagging (Object)

Elements:
- enabled
- vlan_id
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **vlan_id** (`object`) - Vlan ID (Integer, String)
          - **svis** (`object`) - Svis (Object)

Elements:
- ipv4
- ipv6
            - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- assignment_mode
- address
- gateway
- nameservers
            - **ipv6** (`object`) - IPv6 (Object)

Elements:
- assignment_mode
- address
- gateway
- nameservers
          - **pppoe** (`object`) - Pppoe (Object)

Elements:
- enabled
- authentication
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- enabled
- username
- password
        - **wan2** (`object`) - Wan2 (Object)

Elements:
- enabled
- vlan_tagging
- svis
- pppoe
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **vlan_tagging** (`object`) - Vlan Tagging (Object)

Elements:
- enabled
- vlan_id
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **vlan_id** (`object`) - Vlan ID (Integer, String)
          - **svis** (`object`) - Svis (Object)

Elements:
- ipv4
- ipv6
            - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- assignment_mode
- address
- gateway
- nameservers
            - **ipv6** (`object`) - IPv6 (Object)

Elements:
- assignment_mode
- address
- gateway
- nameservers
          - **pppoe** (`object`) - Pppoe (Object)

Elements:
- enabled
- authentication
            - **enabled** (`boolean`) - Enabled (Boolean)
            - **authentication** (`object`) - Authentication (Object)

Elements:
- enabled
- username
- password
    - **cellular_sims** (`object`) - Cellular Sims (Object)

Elements:
- sims
- sim_ordering
- sim_failover
      - **sims** (`array`) - Sims (List - Object)

Elements:
- slot
- is_primary
- apns
- sim_order
        - **slot** (`string`) - Slot (String)
- Allowed values: sim1, sim2, sim3
          - Allowed: `sim1`, `sim2`, `sim3`
        - **is_primary** (`boolean`) - Is Primary (Boolean)
        - **apns** (`array`) - Apns (List - Object)

Elements:
- name (required)
- allowed_ip_types (required)
- authentication
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **allowed_ip_types** (`array`) **(required)** - Allowed IP Types (List - String)
          - **authentication** (`object`) - Authentication (Object)

Elements:
- type
- username
- password
            - **type** (`string`) - Type (String)
- Allowed values: chap, none, pap
              - Allowed: `chap`, `none`, `pap`
            - **username** (`string`) - Username (String)
- Minimum length: 1
- Maximum length: 127
              - Length: 1 - 127
            - **password** (`string`) - Password (String)
- Minimum length: 5
- Maximum length: 64
              - Length: 5 - 64
        - **sim_order** (`integer`) - Sim Order (Integer)
- Minimum value: 1
- Maximum value: 3
          - Range: 1 - 3
      - **sim_ordering** (`array`) - Sim Ordering (List - String)
      - **sim_failover** (`object`) - Sim Failover (Object)

Elements:
- enabled
- timeout
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **timeout** (`integer`) - Timeout (Integer)
- Minimum value: 1
- Maximum value: 600
          - Range: 1 - 600
    - **cellular_gateway** (`object`) - Cellular Gateway (Object)

Elements:
- name
- lan
- port_forwarding_rules
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **lan** (`object`) - Lan (Object)

Elements:
- reserved_ip_ranges
- fixed_ip_assignments
        - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
          - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
          - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name
- ip (required)
- mac (required)
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
          - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
      - **port_forwarding_rules** (`array`) - Port Forwarding Rules (List - Object)

Elements:
- name
- lan_ip (required)
- public_port
- local_port
- allowed_ips
- p...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **lan_ip** (`string`) **(required)** - Lan IP (String)
- IPv4 or IPv6 address
        - **public_port** (`object`) - Public Port (Integer, String)
        - **local_port** (`object`) - Local Port (Integer, String)
        - **allowed_ips** (`array`) - Allowed IPs (List - String)
        - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TCP, UDP, tcp, udp
          - Allowed: `TCP`, `UDP`, `tcp`, `udp`
        - **access** (`string`) **(required)** - Access (String)
- Allowed values: Any, ANY, any, Restricted, restricted, RESTRICTED
          - Allowed: `Any`, `ANY`, `any`, `Restricted`, `restricted`, `RESTRICTED`
    - **management_interface** (`object`) - Management Interface (Object)

Elements:
- wan1
- wan2
- lan_ip
      - **wan1** (`object`) - Wan1 (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
- wa...
        - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
        - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
        - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
        - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
          - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
        - **static_dns** (`array`) - Static DNS (List - String)
        - **vlan** (`object`) - Vlan (Integer, String)
        - **wan** (`string`) - WAN (String)
- Allowed values: disabled, enabled, not configured
          - Allowed: `disabled`, `enabled`, `not configured`
      - **wan2** (`object`) - Wan2 (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
- wa...
        - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
        - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
        - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
        - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
          - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
        - **static_dns** (`array`) - Static DNS (List - String)
        - **vlan** (`object`) - Vlan (Integer, String)
        - **wan** (`string`) - WAN (String)
- Allowed values: disabled, enabled, not configured
          - Allowed: `disabled`, `enabled`, `not configured`
      - **lan_ip** (`object`) - Lan IP (Object)

Elements:
- using_static_ip
- static_ip
- static_gateway_ip
- static_subnet_mask
- static_dns
- vlan
        - **using_static_ip** (`boolean`) - Using Static IP (Boolean)
        - **static_ip** (`string`) - Static IP (String)
- IPv4 or IPv6 address
        - **static_gateway_ip** (`string`) - Static Gateway IP (String)
- IPv4 or IPv6 address
        - **static_subnet_mask** (`string`) - Static Subnet Mask (String)
          - Pattern: `^(255|254|252|248|240|224|192|128|0+)(\.0|\.128|\.192|\.224|\.240|\.248|\.252|\.254|\.255){0,3}$`
        - **static_dns** (`array`) - Static DNS (List - String)
        - **vlan** (`object`) - Vlan (Integer, String)
    - **switch** (`object`) - Switch (Object)

Elements:
- name
- ports
- routing_interfaces_dhcp
- routing_static_routes
- warm_spare
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **ports** (`array`) - Ports (List - Object)

Elements:
- name
- tags
- enabled
- type
- vlan
- vlan_name
- voice_vlan
- voice_vlan_name
- allo...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **tags** (`array`) - Tags (List - String)
        - **enabled** (`boolean`) - Enabled (Boolean)
        - **type** (`string`) - Type (String)
- Allowed values: access, routed, stack, trunk
          - Allowed: `access`, `routed`, `stack`, `trunk`
        - **vlan** (`object`) - Vlan (Integer, String)
        - **vlan_name** (`string`) - Vlan Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **voice_vlan** (`object`) - Voice Vlan (Integer, String)
        - **voice_vlan_name** (`string`) - Voice Vlan Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **allowed_vlans** (`object`) - Allowed Vlans (Integer, String)
        - **stp_guard** (`string`) - Stp Guard (String)
- Allowed values: bpdu guard, disabled, loop guard, root guard
          - Allowed: `bpdu guard`, `disabled`, `loop guard`, `root guard`
        - **link_negotiation** (`string`) - Link Negotiation (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **udld** (`string`) - Udld (String)
- Allowed values: Alert only, Enforce
          - Allowed: `Alert only`, `Enforce`
        - **access_policy_type** (`string`) - Access Policy Type (String)
- Allowed values: Custom access policy, MAC allow list, Open, Sticky MAC allow list
          - Allowed: `Custom access policy`, `MAC allow list`, `Open`, `Sticky MAC allow list`
        - **mac_allow_list** (`array`) - MAC Allow List (List - String)
        - **sticky_mac_allow_list** (`array`) - Sticky MAC Allow List (List - String)
        - **sticky_mac_allow_list_limit** (`integer`) - Sticky MAC Allow List Limit (Integer)
- Minimum value: 1
- Maximum value: 10
          - Range: 1 - 10
        - **peer_sgt_capable** (`boolean`) - Peer SGT Capable (Boolean)
        - **dai_trusted** (`boolean`) - Dai Trusted (Boolean)
        - **profile** (`object`) - Profile (Object)

Elements:
- enabled
- iname
- name
          - **enabled** (`boolean`) - Enabled (Boolean)
          - **iname** (`string`) - Iname (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **dot3az** (`boolean`) - Dot3Az (Boolean)
        - **poe** (`boolean`) - Poe (Boolean)
        - **isolation** (`boolean`) - Isolation (Boolean)
        - **rstp** (`boolean`) - Rstp (Boolean)
        - **storm_control** (`boolean`) - Storm Control (Boolean)
        - **flexible_stacking** (`boolean`) - Flexible Stacking (Boolean)
        - **port_id_ranges** (`array`) - Port ID Ranges (List - Object)

Elements:
- slot
- module
- from (required)
- to (required)
          - **slot** (`integer`) - Slot (Integer)
          - **module** (`string`) - Module (String)
          - **from** (`object`) **(required)** - From (Integer, String)
          - **to** (`object`) **(required)** - To (Integer, String)
        - **port_schedule_name** (`string`) - Port Schedule Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **access_policy_name** (`string`) - Access Policy Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **adaptive_policy_group_name** (`string`) - Adaptive Policy Group Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
      - **routing_interfaces_dhcp** (`object`) - Routing Interfaces DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_opti...
        - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
          - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
        - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
        - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
          - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
        - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
          - Allowed: `custom`, `googlePublicDns`, `openDns`
        - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
        - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
        - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
          - **code** (`string`) **(required)** - Code (String)
            - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
            - Allowed: `hex`, `integer`, `ip`, `text`
          - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
          - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
          - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **boot_options** (`boolean`) - Boot Options (Boolean)
      - **routing_static_routes** (`array`) - Routing Static Routes (List - Object)

Elements:
- name
- subnet
- next_hop_ip
- advertise_via_ospf
- prefer_over_ospf_r...
        - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **subnet** (`string`) - Subnet (String)
          - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
        - **next_hop_ip** (`string`) - Next Hop IP (String)
- IPv4 or IPv6 address
        - **advertise_via_ospf** (`boolean`) - Advertise Via OSPF (Boolean)
        - **prefer_over_ospf_routes** (`boolean`) - Prefer Over OSPF Routes (Boolean)
        - **management_next_hop** (`string`) - Management Next Hop (String)
- IPv4 or IPv6 address
      - **warm_spare** (`object`) - Warm Spare (Object)

Elements:
- enabled (required)
- spare_device
        - **enabled** (`boolean`) **(required)** - Enabled (Boolean)
        - **spare_device** (`string`) - Spare Device (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
    - **switch_routing_interfaces** (`array`) - Switch Routing Interfaces (List - Object)

Elements:
- name
- subnet
- interface_ip
- multicast_routing
- vlan_id
- defa...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **subnet** (`string`) - Subnet (String)
        - Pattern: `^((25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\.){3}(25[0-5]|2[0-4][0-9]|1[0-9]{2}|[1-9]?[0-9])\/([1-9]|[12][0-9]|3[0-2])$`
      - **interface_ip** (`string`) - Interface IP (String)
- IPv4 or IPv6 address
      - **multicast_routing** (`string`) - Multicast Routing (String)
- Allowed values: IGMP snooping querier, disabled, enabled
        - Allowed: `IGMP snooping querier`, `disabled`, `enabled`
      - **vlan_id** (`object`) - Vlan ID (Integer, String)
      - **default_gateway** (`string`) - Default Gateway (String)
- IPv4 or IPv6 address
      - **static_v4_dns1** (`string`) - Static V4 Dns1 (String)
- IPv4 or IPv6 address
      - **static_v4_dns2** (`string`) - Static V4 Dns2 (String)
- IPv4 or IPv6 address
      - **uplink_v4** (`boolean`) - Uplink V4 (Boolean)
      - **uplink_v6** (`boolean`) - Uplink V6 (Boolean)
      - **ospf_settings** (`object`) - OSPF Settings (Object)

Elements:
- area
- cost
- is_passive
        - **area** (`object`) - Area (String, String, Integer)
        - **cost** (`integer`) - Cost (Integer)
- Minimum value: 1
- Maximum value: 65535
          - Range: 1 - 65535
        - **is_passive** (`boolean`) - Is Passive (Boolean)
      - **ipv6** (`object`) - IPv6 (Object)

Elements:
- assignment_mode
- prefix
- address
- gateway
- static_v6_dns1
- static_v6_dns2
        - **assignment_mode** (`string`) - Assignment Mode (String)
- Allowed values: eui-64, static
          - Allowed: `eui-64`, `static`
        - **prefix** (`string`) - Prefix (String)
- IPv4 or IPv6 address
        - **address** (`string`) - Address (String)
- IPv4 or IPv6 address
        - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
        - **static_v6_dns1** (`string`) - Static V6 Dns1 (String)
- IPv4 or IPv6 address
        - **static_v6_dns2** (`string`) - Static V6 Dns2 (String)
- IPv4 or IPv6 address
      - **dhcp** (`object`) - DHCP (Object)

Elements:
- dhcp_mode
- dhcp_relay_server_ips
- dhcp_lease_time
- dns_nameservers_option
- dns_custom_nam...
        - **dhcp_mode** (`string`) - DHCP Mode (String)
- Allowed values: dhcpDisabled, dhcpRelay, dhcpServer
          - Allowed: `dhcpDisabled`, `dhcpRelay`, `dhcpServer`
        - **dhcp_relay_server_ips** (`array`) - DHCP Relay Server IPs (List - String)
        - **dhcp_lease_time** (`string`) - DHCP Lease Time (String)
- Allowed values: 1 day, 1 hour, 1 week, 12 hours, 30 minutes, 4 hours
          - Allowed: `1 day`, `1 hour`, `1 week`, `12 hours`, `30 minutes`, `4 hours`
        - **dns_nameservers_option** (`string`) - DNS Nameservers Option (String)
- Allowed values: custom, googlePublicDns, openDns
          - Allowed: `custom`, `googlePublicDns`, `openDns`
        - **dns_custom_nameservers** (`array`) - DNS Custom Nameservers (List - String)
        - **boot_next_server** (`string`) - Boot Next Server (String)
- IPv4 or IPv6 address
        - **boot_file_name** (`string`) - Boot File Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127
        - **dhcp_options** (`array`) - DHCP Options (List - Object)

Elements:
- code (required)
- type (required)
- value (required)
          - **code** (`string`) **(required)** - Code (String)
            - Pattern: `^([2-9]|1[0-9][0-9]?|2[0-9]|2[0-5][0-4]|[3-9][0-9])$`
          - **type** (`string`) **(required)** - Type (String)
- Allowed values: hex, integer, ip, text
            - Allowed: `hex`, `integer`, `ip`, `text`
          - **value** (`string`) **(required)** - Value (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **reserved_ip_ranges** (`array`) - Reserved IP Ranges (List - Object)

Elements:
- start (required)
- end (required)
- comment (required)
          - **start** (`string`) **(required)** - Start (String)
- IPv4 or IPv6 address
          - **end** (`string`) **(required)** - End (String)
- IPv4 or IPv6 address
          - **comment** (`string`) **(required)** - Comment (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
        - **fixed_ip_assignments** (`array`) - Fixed IP Assignments (List - Object)

Elements:
- name (required)
- mac (required)
- ip (required)
          - **name** (`string`) **(required)** - Name (String)
- Minimum length: 1
- Maximum length: 127
            - Length: 1 - 127
          - **mac** (`string`) **(required)** - MAC (String)
- MAC address (XX:XX:XX:XX:XX:XX)
            - Pattern: `^([0-9A-Fa-f]{2}[:]){5}([0-9A-Fa-f]{2})$`
          - **ip** (`string`) **(required)** - IP (String)
- IPv4 or IPv6 address
        - **boot_options** (`boolean`) - Boot Options (Boolean)
    - **wireless** (`object`) - Wireless (Object)

Elements:
- name
- alternate_management_interface_ipv6
- bluetooth_settings
- electronic_shelf_label
...
      - **name** (`string`) - Name (String)
- Minimum length: 1
- Maximum length: 127
        - Length: 1 - 127
      - **alternate_management_interface_ipv6** (`object`) - Alternate Management Interface IPv6 (Object)

Elements:
- protocol
- assignment_mode
- address
- gateway
- prefix
- name...
        - **protocol** (`string`) - Protocol (String)
- Allowed values: ipv4, ipv6
          - Allowed: `ipv4`, `ipv6`
        - **assignment_mode** (`string`) - Assignment Mode (String)
- Allowed values: dynamic, static
          - Allowed: `dynamic`, `static`
        - **address** (`string`) - Address (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
        - **prefix** (`string`) - Prefix (String)
- Minimum length: 1
- Maximum length: 1024
          - Length: 1 - 1024
        - **nameservers** (`array`) - Nameservers (List - String)
      - **bluetooth_settings** (`object`) - Bluetooth Settings (Object)

Elements:
- uuid
- major
- minor
        - **uuid** (`string`) - Uuid (String)
          - Pattern: `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{3,4}-[0-9a-fA-F]{12}$`
        - **major** (`integer`) - Major (Integer)
- Maximum value: 31
          - Range: .. - 31
        - **minor** (`integer`) - Minor (Integer)
- Maximum value: 125
          - Range: .. - 125
      - **electronic_shelf_label** (`object`) - Electronic Shelf Label (Object)

Elements:
- channel
- enabled
        - **channel** (`string`) - Channel (String)
        - **enabled** (`boolean`) - Enabled (Boolean)
      - **radio_settings** (`object`) - Radio Settings (Object)

Elements:
- two_four_ghz_settings
- five_ghz_settings
- rf_profile_name
        - **two_four_ghz_settings** (`object`) - Two Four Ghz Settings (Object)

Elements:
- channel
- target_power
          - **channel** (`integer`) - Channel (Integer)
- Allowed values: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13
            - Allowed: `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`, `13`
          - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
        - **five_ghz_settings** (`object`) - Five Ghz Settings (Object)

Elements:
- channel
- channel_width
- target_power
          - **channel** (`integer`) - Channel (Integer)
- Allowed values: 36, 40, 44, 48, 52, 56, 60, 64, 100, 104, 108, 112, 116, 120, 124, 128, 132, 136, 14...
            - Allowed: `36`, `40`, `44`, `48`, `52`, `56`, `60`, `64`, `100`, `104`, `108`, `112`, `116`, `120`, `124`, `... +10 more`
          - **channel_width** (`integer`) - Channel Width (Integer)
- Allowed values: 0, 20, 40, 80, 160
            - Allowed: `0`, `20`, `40`, `80`, `160`
          - **target_power** (`integer`) - Target Power (Integer)
- Minimum value: 2
- Maximum value: 30
            - Range: 2 - 30
        - **rf_profile_name** (`string`) - Rf Profile Name (String)
- Minimum length: 1
- Maximum length: 127
          - Length: 1 - 127