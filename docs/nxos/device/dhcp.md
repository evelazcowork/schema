# NXOS: dhcp

DHCP (Object)

Elements:
- ip_dhcp_relay
- ip_dhcp_smart_relay_global
- ip_dhcp_packet_strict_validation
- ipv6_dhcp_relay
- ip_dhcp_snooping

## Attributes

- **ip_dhcp_relay** (`object`) - IP DHCP Relay (Object)

Elements:
- enabled
- information_option
- information_option_trust
- information_option_vpn
- i...
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **information_option** (`boolean`) - Information Option (Boolean)
  - **information_option_trust** (`boolean`) - Information Option Trust (Boolean)
  - **information_option_vpn** (`boolean`) - Information Option VPN (Boolean)
  - **information_trust_all** (`boolean`) - Information Trust All (Boolean)
  - **information_option_server_id_override** (`boolean`) - Information Option Server ID Override (Boolean)
  - **sub_option_circuit_id_customized** (`boolean`) - Sub Option Circuit ID Customized (Boolean)
  - **sub_option_circuit_id_format_string** (`string`) - Sub Option Circuit ID Format String (String)
  - **sub_option_type_cisco** (`boolean`) - Sub Option Type Cisco (Boolean)
  - **sub_option_format_non_tlv** (`boolean`) - Sub Option Format Non Tlv (Boolean)
  - **v4_over_v6** (`boolean`) - V4 Over V6 (Boolean)
- **ip_dhcp_smart_relay_global** (`boolean`) - IP DHCP Smart Relay Global (Boolean)
- **ip_dhcp_packet_strict_validation** (`boolean`) - IP DHCP Packet Strict Validation (Boolean)
- **ipv6_dhcp_relay** (`object`) - IPv6 DHCP Relay (Object)

Elements:
- enabled
- information_option_vpn
- option_type_cisco
- option79
- iapd_route_add
-...
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **information_option_vpn** (`boolean`) - Information Option VPN (Boolean)
  - **option_type_cisco** (`boolean`) - Option Type Cisco (Boolean)
  - **option79** (`boolean`) - Option79 (Boolean)
  - **iapd_route_add** (`boolean`) - Iapd Route Add (Boolean)
  - **smart_relay_global** (`boolean`) - Smart Relay Global (Boolean)
- **ip_dhcp_snooping** (`object`) - IP DHCP Snooping (Object)

Elements:
- enabled
- information_option
- verify_mac_address
- sub_option_format_non_tlv
- s...
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **information_option** (`boolean`) - Information Option (Boolean)
  - **verify_mac_address** (`boolean`) - Verify MAC Address (Boolean)
  - **sub_option_format_non_tlv** (`boolean`) - Sub Option Format Non Tlv (Boolean)
  - **sub_option_circuit_id_format_string** (`string`) - Sub Option Circuit ID Format String (String)