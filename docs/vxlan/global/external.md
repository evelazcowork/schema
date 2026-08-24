# VXLAN: Global - external

_Generated: 2026-08-18 11:29_

External (Object)

Elements:
- bgp_asn (required)
- enable_nxapi_http
- nxapi_http_port
- enable_nxapi_https
- nxapi_https_port
- auth_proto
- ptp
- snmp_server_host_trap
- netflow
- bootstrap
- aaa_freeform

## Attributes

- **bgp_asn** (`string`) **(required)** - BGP Asn (String)
  - Pattern: `^(?:\d{1,10}|\d{1,5}\.\d{1,5})$`
- **enable_nxapi_http** (`boolean`) - Enable Nxapi Http (Boolean)
- Default value: false
  - Default: `false`
- **nxapi_http_port** (`integer`) - Nxapi Http Port (Integer)
- Default value: 80
  - Default: `80`
- **enable_nxapi_https** (`boolean`) - Enable Nxapi Https (Boolean)
- Default value: true
  - Default: `true`
- **nxapi_https_port** (`integer`) - Nxapi Https Port (Integer)
- Default value: 443
  - Default: `443`
- **auth_proto** (`string`) - Auth Proto (String)
- Default value: MD5
- Allowed values: MD5, SHA, MD5_DES, MD5_AES, SHA_DES, SHA_AES
  - Allowed: `MD5`, `SHA`, `MD5_DES`, `MD5_AES`, `SHA_DES`, `SHA_AES` | Default: `MD5`
- **ptp** (`object`) - PTP (Object)

Elements:
- enable
- domain_id
- lb_id
  - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
    - Default: `false`
  - **domain_id** (`integer`) - Domain ID (Integer)
- Maximum value: 127
    - Range: .. - 127
  - **lb_id** (`integer`) - Lb ID (Integer)
- Maximum value: 1023
    - Range: .. - 1023
- **snmp_server_host_trap** (`boolean`) - SNMP Server Host Trap (Boolean)
- Default value: true
  - Default: `true`
- **netflow** (`object`) - Netflow (Object)

Elements:
- enable
- exporter
- record
- monitor
  - **enable** (`boolean`) - Enable (Boolean)
- Default value: false
    - Default: `false`
  - **exporter** (`array`) - Exporter (List - Object)

Elements:
- name (required)
- ip_address (required)
- vrf
- source_interface (required)
- udp_...
    - **name** (`string`) **(required)** - Name (String)
    - **ip_address** (`string`) **(required)** - IP Address (String)
- IPv4 or IPv6 address
    - **vrf** (`string`) - VRF (String)
    - **source_interface** (`string`) **(required)** - Source Interface (String)
      - Pattern: `(?i)^(?:mgmt0|(?:e|eth(?:ernet)?)\d(?:/\d+){1,2}(?:\.\d{1,4})?)$`
    - **udp_port** (`integer`) **(required)** - Udp Port (Integer)
- Minimum value: 1
- Maximum value: 65535
      - Range: 1 - 65535
  - **record** (`array`) - Record (List - Object)

Elements:
- name (required)
- template (required)
- layer2
    - **name** (`string`) **(required)** - Name (String)
    - **template** (`string`) **(required)** - Template (String)
- Allowed values: netflow_ipv4_record, netflow_l2_record
      - Allowed: `netflow_ipv4_record`, `netflow_l2_record`
    - **layer2** (`boolean`) - Layer2 (Boolean)
  - **monitor** (`array`) - Monitor (List - Object)

Elements:
- name (required)
- record (required)
- exporter1 (required)
- exporter2
    - **name** (`string`) **(required)** - Name (String)
    - **record** (`string`) **(required)** - Record (String)
    - **exporter1** (`string`) **(required)** - Exporter1 (String)
    - **exporter2** (`string`) - Exporter2 (String)
- **bootstrap** (`object`) - Bootstrap (Object)

Elements:
- enable_bootstrap
- enable_local_dhcp_server
- dhcp_version
- dhcp_v4
- dhcp_v6
- enable_...
  - **enable_bootstrap** (`boolean`) - Enable Bootstrap (Boolean)
- Default value: false
    - Default: `false`
  - **enable_local_dhcp_server** (`boolean`) - Enable Local DHCP Server (Boolean)
- Default value: false
    - Default: `false`
  - **dhcp_version** (`string`) - DHCP Version (String)
- Allowed values: DHCPv4, DHCPv6
    - Allowed: `DHCPv4`, `DHCPv6`
  - **dhcp_v4** (`object`) - DHCP V4 (Object)

Elements:
- scope_start_address (required)
- scope_end_address (required)
- switch_mgmt_default_gw (re...
    - **scope_start_address** (`string`) **(required)** - Scope Start Address (String)
- IPv4 or IPv6 address
    - **scope_end_address** (`string`) **(required)** - Scope End Address (String)
- IPv4 or IPv6 address
    - **switch_mgmt_default_gw** (`string`) **(required)** - Switch MGMT Default Gw (String)
- IPv4 or IPv6 address
    - **mgmt_prefix** (`integer`) **(required)** - MGMT Prefix (Integer)
- Minimum value: 8
- Maximum value: 30
      - Range: 8 - 30
    - **multi_subnet_scope** (`string`) - Multi Subnet Scope (String)
    - **domain_name** (`string`) - Domain Name (String)
  - **dhcp_v6** (`object`) - DHCP V6 (Object)

Elements:
- scope_start_address (required)
- scope_end_address (required)
- switch_mgmt_default_gw (re...
    - **scope_start_address** (`string`) **(required)** - Scope Start Address (String)
- IPv4 or IPv6 address
    - **scope_end_address** (`string`) **(required)** - Scope End Address (String)
- IPv4 or IPv6 address
    - **switch_mgmt_default_gw** (`string`) **(required)** - Switch MGMT Default Gw (String)
- IPv4 or IPv6 address
    - **mgmt_prefix** (`integer`) **(required)** - MGMT Prefix (Integer)
- Minimum value: 64
- Maximum value: 126
      - Range: 64 - 126
    - **multi_subnet_scope** (`string`) - Multi Subnet Scope (String)
    - **domain_name** (`string`) - Domain Name (String)
  - **enable_cdp_mgmt** (`boolean`) - Enable CDP MGMT (Boolean)
- Default value: false
    - Default: `false`
  - **bootstrap_freeform** (`string`) - Bootstrap Freeform (String)
- **aaa_freeform** (`string`) - AAA Freeform (String)