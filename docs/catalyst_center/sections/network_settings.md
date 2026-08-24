# CATALYST_CENTER: network_settings

Network Settings (Object)

Elements:
- aaa_servers
- network
- telemetry
- device_credentials
- ip_pools

## Attributes

- **aaa_servers** (`array`) - AAA Servers (List - Object)

Elements:
- name (required)
- client_and_endpoint_aaa
- network_aaa
  - **name** (`string`) **(required)** - Name (String)
  - **client_and_endpoint_aaa** (`object`) - Client And Endpoint AAA (Object)

Elements:
- server_type (required)
- protocol (required)
- primary_ip
- secondary_ip
-...
    - **server_type** (`string`) **(required)** - Server Type (String)
- Allowed values: ISE, AAA
      - Allowed: `ISE`, `AAA`
    - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TACACS, RADIUS
      - Allowed: `TACACS`, `RADIUS`
    - **primary_ip** (`string`) - Primary IP (String)
- IPv4 or IPv6 address
    - **secondary_ip** (`string`) - Secondary IP (String)
- IPv4 or IPv6 address
    - **pan** (`string`) - Pan (String)
- IPv4 or IPv6 address
    - **shared_secret** (`string`) - Shared Secret (String)
  - **network_aaa** (`object`) - Network AAA (Object)

Elements:
- server_type (required)
- protocol (required)
- primary_ip
- secondary_ip
- pan
- share...
    - **server_type** (`string`) **(required)** - Server Type (String)
- Allowed values: ISE, AAA
      - Allowed: `ISE`, `AAA`
    - **protocol** (`string`) **(required)** - Protocol (String)
- Allowed values: TACACS, RADIUS
      - Allowed: `TACACS`, `RADIUS`
    - **primary_ip** (`string`) - Primary IP (String)
- IPv4 or IPv6 address
    - **secondary_ip** (`string`) - Secondary IP (String)
- IPv4 or IPv6 address
    - **pan** (`string`) - Pan (String)
- IPv4 or IPv6 address
    - **shared_secret** (`string`) - Shared Secret (String)
- **network** (`array`) - Network (List - Object)

Elements:
- name (required)
- dhcp_servers
- domain_name
- banner
- dns_servers
- timezone
- nt...
  - **name** (`string`) **(required)** - Name (String)
  - **dhcp_servers** (`array`) - DHCP Servers (List - String)
  - **domain_name** (`string`) - Domain Name (String)
  - **banner** (`string`) - Banner (String)
  - **dns_servers** (`array`) - DNS Servers (List - String)
  - **timezone** (`string`) - Timezone (String)
  - **ntp_servers** (`array`) - NTP Servers (List - String)
- **telemetry** (`array`) - Telemetry (List - Object)

Elements:
- name (required)
- wired_data_collection (required)
- wireless_telemetry (required...
  - **name** (`string`) **(required)** - Name (String)
  - **wired_data_collection** (`boolean`) **(required)** - Wired Data Collection (Boolean)
- Default value: true
    - Default: `true`
  - **wireless_telemetry** (`boolean`) **(required)** - Wireless Telemetry (Boolean)
- Default value: false
    - Default: `false`
  - **enable_netflow_collector_on_devices** (`boolean`) **(required)** - Enable Netflow Collector On Devices (Boolean)
- Default value: false
    - Default: `false`
  - **catalyst_center_as_network_collector** (`boolean`) **(required)** - Catalyst Center AS Network Collector (Boolean)
- Default value: true
    - Default: `true`
  - **netflow_collector_ip_address** (`string`) - Netflow Collector IP Address (String)
- IPv4 or IPv6 address
  - **netflow_collector_port** (`integer`) - Netflow Collector Port (Integer)
- Minimum value: 1
- Maximum value: 65535
    - Range: 1 - 65535
  - **snmp_servers** (`array`) - SNMP Servers (List - String)
  - **syslog_servers** (`array`) - Syslog Servers (List - String)
  - **catalyst_center_as_snmp_server** (`boolean`) **(required)** - Catalyst Center AS SNMP Server (Boolean)
- Default value: true
    - Default: `true`
  - **catalyst_center_as_syslog_server** (`boolean`) **(required)** - Catalyst Center AS Syslog Server (Boolean)
- Default value: true
    - Default: `true`
- **device_credentials** (`object`) - Device Credentials (Object)

Elements:
- cli_credentials
- https_read_credentials
- https_write_credentials
- snmpv3_cre...
  - **cli_credentials** (`array`) - CLI Credentials (List - Object)

Elements:
- name (required)
- username (required)
- password (required)
- enable
    - **name** (`string`) **(required)** - Name (String)
    - **username** (`string`) **(required)** - Username (String)
    - **password** (`string`) **(required)** - Password (String)
    - **enable** (`string`) - Enable (String)
  - **https_read_credentials** (`array`) - Https Read Credentials (List - Object)

Elements:
- name (required)
- username (required)
- password (required)
- port
    - **name** (`string`) **(required)** - Name (String)
    - **username** (`string`) **(required)** - Username (String)
    - **password** (`string`) **(required)** - Password (String)
    - **port** (`integer`) - Port (Integer)
- Default value: 443
- Minimum value: 1
- Maximum value: 65535
      - Default: `443` | Range: 1 - 65535
  - **https_write_credentials** (`array`) - Https Write Credentials (List - Object)

Elements:
- name (required)
- username (required)
- password (required)
- port
    - **name** (`string`) **(required)** - Name (String)
    - **username** (`string`) **(required)** - Username (String)
    - **password** (`string`) **(required)** - Password (String)
    - **port** (`integer`) - Port (Integer)
- Default value: 443
- Minimum value: 1
- Maximum value: 65535
      - Default: `443` | Range: 1 - 65535
  - **snmpv3_credentials** (`array`) - Snmpv3 Credentials (List - Object)

Elements:
- name (required)
- auth_type
- privacy_type
- snmp_mode (required)
- user...
    - **name** (`string`) **(required)** - Name (String)
    - **auth_type** (`string`) - Auth Type (String)
- Default value: SHA
- Allowed values: SHA, MD5
      - Allowed: `SHA`, `MD5` | Default: `SHA`
    - **privacy_type** (`string`) - Privacy Type (String)
- Default value: AES128
- Allowed values: AES256, AES192, AES128
      - Allowed: `AES256`, `AES192`, `AES128` | Default: `AES128`
    - **snmp_mode** (`string`) **(required)** - SNMP Mode (String)
- Allowed values: AUTHPRIV, AUTHNOPRIV, NOAUTHNOPRIV
      - Allowed: `AUTHPRIV`, `AUTHNOPRIV`, `NOAUTHNOPRIV`
    - **username** (`string`) **(required)** - Username (String)
    - **auth_password** (`string`) **(required)** - Auth Password (String)
    - **privacy_password** (`string`) **(required)** - Privacy Password (String)
  - **snmpv2_read_credentials** (`array`) - Snmpv2 Read Credentials (List - Object)

Elements:
- name (required)
- read_community (required)
    - **name** (`string`) **(required)** - Name (String)
    - **read_community** (`string`) **(required)** - Read Community (String)
  - **snmpv2_write_credentials** (`array`) - Snmpv2 Write Credentials (List - Object)

Elements:
- name (required)
- write_community (required)
    - **name** (`string`) **(required)** - Name (String)
    - **write_community** (`string`) **(required)** - Write Community (String)
- **ip_pools** (`array`) - IP Pools (List - Object)

Elements:
- name (required)
- ip_address_space (required)
- type
- dhcp_servers
- dns_servers
...
  - **name** (`string`) **(required)** - Name (String)
  - **ip_address_space** (`string`) **(required)** - IP Address Space (String)
- Default value: IPv4
- Allowed values: IPv4, IPv6
    - Allowed: `IPv4`, `IPv6` | Default: `IPv4`
  - **type** (`string`) - Type (String)
- Default value: Generic
- Allowed values: Generic, Tunnel
    - Allowed: `Generic`, `Tunnel` | Default: `Generic`
  - **dhcp_servers** (`array`) - DHCP Servers (List - String)
  - **dns_servers** (`array`) - DNS Servers (List - String)
  - **gateway** (`string`) - Gateway (String)
  - **ip_pool_cidr** (`string`) - IP Pool Cidr (String)
- IPv4 or IPv6 address
  - **ip_pools_reservations** (`array`) - IP Pools Reservations (List - Object)

Elements:
- name (required)
- prefix_length
- subnet
- gateway
- type
- dhcp_serv...
    - **name** (`string`) **(required)** - Name (String)
    - **prefix_length** (`integer`) - Prefix Length (Integer)
- Minimum value: 1
- Maximum value: 120
      - Range: 1 - 120
    - **subnet** (`string`) - Subnet (String)
- IPv4 or IPv6 address
    - **gateway** (`string`) - Gateway (String)
- IPv4 or IPv6 address
    - **type** (`string`) - Type (String)
- Default value: Generic
- Allowed values: Generic, LAN, WAN, Management, Service
      - Allowed: `Generic`, `LAN`, `WAN`, `Management`, `Service` | Default: `Generic`
    - **dhcp_servers** (`array`) - DHCP Servers (List - String)
    - **dns_servers** (`array`) - DNS Servers (List - String)