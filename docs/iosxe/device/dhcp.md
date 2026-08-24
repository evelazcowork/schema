# IOSXE: dhcp

DHCP (Object)

Elements:
- compatibility_suboption_link_selection
- compatibility_suboption_server_override
- relay_information_trust_all
- relay_information_option_default
- relay_information_option_vpn
- relay_bootp_ignore
- snooping
- snooping_information_option
- snooping_information_option_allow_untrusted
- snooping_information_option_format_remote_id_hostname
- snooping_information_option_format_remote_id_string
- snooping_vlans

## Attributes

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