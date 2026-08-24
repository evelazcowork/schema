# IOSXE: dot1x

Dot1X (Object)

Elements:
- auth_fail_eapol
- credentials
- critical_eapol
- critical_eapol_block
- critical_eapol_config_block
- critical_recovery_delay
- guest_vlan_supplicant
- test_timeout
- logging_verbose
- supplicant_controlled_transient
- supplicant_force_multicast
- system_auth_control

## Attributes

- **auth_fail_eapol** (`boolean`) - Auth Fail Eapol (Boolean)
- **credentials** (`array`) - Credentials (List - Object)

Elements:
- profile_name (required)
- description
- username
- password_type
- password
- p...
  - **profile_name** (`string`) **(required)** - Profile Name (String)
  - **description** (`string`) - Description (String)
  - **username** (`string`) - Username (String)
  - **password_type** (`object`) - Password Type (String, String)
  - **password** (`string`) - Password (String)
  - **pki_trustpoint** (`string`) - PKI Trustpoint (String)
  - **anonymous_id** (`string`) - Anonymous ID (String)
- **critical_eapol** (`boolean`) - Critical Eapol (Boolean)
- **critical_eapol_block** (`boolean`) - Critical Eapol Block (Boolean)
- **critical_eapol_config_block** (`boolean`) - Critical Eapol Config Block (Boolean)
- **critical_recovery_delay** (`object`) - Critical Recovery Delay (Integer, String)
- **guest_vlan_supplicant** (`boolean`) - Guest Vlan Supplicant (Boolean)
- **test_timeout** (`object`) - Test Timeout (Integer, String)
- **logging_verbose** (`boolean`) - Logging Verbose (Boolean)
- **supplicant_controlled_transient** (`boolean`) - Supplicant Controlled Transient (Boolean)
- **supplicant_force_multicast** (`boolean`) - Supplicant Force Multicast (Boolean)
- **system_auth_control** (`boolean`) - System Auth Control (Boolean)