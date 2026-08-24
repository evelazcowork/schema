# IOSXE: errdisable

Errdisable (Object)

Elements:
- detect_cause
- flap_setting_cause
- recovery_interval
- recovery_cause

## Attributes

- **detect_cause** (`object`) - Detect Cause (Object)

Elements:
- all
- arp_inspection
- bpduguard
- dhcp_rate_limit
- dtp_flap
- gbic_invalid
- inline...
  - **all** (`boolean`) - All (Boolean)
  - **arp_inspection** (`boolean`) - ARP Inspection (Boolean)
  - **bpduguard** (`boolean`) - Bpduguard (Boolean)
  - **dhcp_rate_limit** (`boolean`) - DHCP Rate Limit (Boolean)
  - **dtp_flap** (`boolean`) - Dtp Flap (Boolean)
  - **gbic_invalid** (`boolean`) - Gbic Invalid (Boolean)
  - **inline_power** (`boolean`) - Inline Power (Boolean)
  - **l2ptguard** (`boolean`) - L2Ptguard (Boolean)
  - **link_flap** (`boolean`) - Link Flap (Boolean)
  - **loopback** (`boolean`) - Loopback (Boolean)
  - **mlacp_minlink** (`boolean`) - Mlacp Minlink (Boolean)
  - **pagp_flap** (`boolean`) - Pagp Flap (Boolean)
  - **pppoe_ia_rate_limit** (`boolean`) - Pppoe Ia Rate Limit (Boolean)
  - **security_violation_shutdown_vlan** (`boolean`) - Security Violation Shutdown Vlan (Boolean)
  - **sfp_config_mismatch** (`boolean`) - Sfp Config Mismatch (Boolean)
  - **small_frame** (`boolean`) - Small Frame (Boolean)
  - **loopdetect** (`boolean`) - Loopdetect (Boolean)
- **flap_setting_cause** (`object`) - Flap Setting Cause (Object)

Elements:
- dtp_flap_max_flaps
- dtp_flap_time
- link_flap_max_flaps
- link_flap_time
- pag...
  - **dtp_flap_max_flaps** (`object`) - Dtp Flap Max Flaps (Integer, String)
  - **dtp_flap_time** (`object`) - Dtp Flap Time (Integer, String)
  - **link_flap_max_flaps** (`object`) - Link Flap Max Flaps (Integer, String)
  - **link_flap_time** (`object`) - Link Flap Time (Integer, String)
  - **pagp_flap_max_flaps** (`object`) - Pagp Flap Max Flaps (Integer, String)
  - **pagp_flap_time** (`object`) - Pagp Flap Time (Integer, String)
- **recovery_interval** (`object`) - Recovery Interval (Integer, String)
- **recovery_cause** (`object`) - Recovery Cause (Object)

Elements:
- all
- arp_inspection
- bpduguard
- channel_misconfig
- dhcp_rate_limit
- dtp_flap
-...
  - **all** (`boolean`) - All (Boolean)
  - **arp_inspection** (`boolean`) - ARP Inspection (Boolean)
  - **bpduguard** (`boolean`) - Bpduguard (Boolean)
  - **channel_misconfig** (`boolean`) - Channel Misconfig (Boolean)
  - **dhcp_rate_limit** (`boolean`) - DHCP Rate Limit (Boolean)
  - **dtp_flap** (`boolean`) - Dtp Flap (Boolean)
  - **gbic_invalid** (`boolean`) - Gbic Invalid (Boolean)
  - **inline_power** (`boolean`) - Inline Power (Boolean)
  - **l2ptguard** (`boolean`) - L2Ptguard (Boolean)
  - **link_flap** (`boolean`) - Link Flap (Boolean)
  - **link_monitor_failure** (`boolean`) - Link Monitor Failure (Boolean)
  - **loopback** (`boolean`) - Loopback (Boolean)
  - **mac_limit** (`boolean`) - MAC Limit (Boolean)
  - **mlacp_minlink** (`boolean`) - Mlacp Minlink (Boolean)
  - **mrp_miscabling** (`boolean`) - Mrp Miscabling (Boolean)
  - **oam_remote_failure** (`boolean`) - Oam Remote Failure (Boolean)
  - **pagp_flap** (`boolean`) - Pagp Flap (Boolean)
  - **port_mode_failure** (`boolean`) - Port Mode Failure (Boolean)
  - **pppoe_ia_rate_limit** (`boolean`) - Pppoe Ia Rate Limit (Boolean)
  - **psp** (`boolean`) - Psp (Boolean)
  - **psecure_violation** (`boolean`) - Psecure Violation (Boolean)
  - **security_violation** (`boolean`) - Security Violation (Boolean)
  - **sfp_config_mismatch** (`boolean`) - Sfp Config Mismatch (Boolean)
  - **small_frame** (`boolean`) - Small Frame (Boolean)
  - **storm_control** (`boolean`) - Storm Control (Boolean)
  - **udld** (`boolean`) - Udld (Boolean)
  - **unicast_flood** (`boolean`) - Unicast Flood (Boolean)
  - **vmps** (`boolean`) - Vmps (Boolean)
  - **loopdetect** (`boolean`) - Loopdetect (Boolean)