# SNMP Configuration Data Model for NX-OS

> Source: https://netascode.cisco.com/docs/data_models/nxos/device/snmp/
> Retrieved: 2026-08-18

## Overview

This data model provides comprehensive SNMP (Simple Network Management Protocol) configuration management for Cisco NX-OS devices, available since v0.2.0. It enables network monitoring and management through configuration of authentication, trap handling, and event monitoring.

## Main Configuration Structure

### Root Level: `snmp`

**Parent:** `configuration` (nxos.devices)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| contact | String | — | No | — |
| location | String | — | No | — |
| engine_id | String | — | No | — |
| global_enforce_priv | Boolean | true/false | No | — |
| logging_level | Choice | emergencies, alerts, critical, errors, warnings, notifications, information, debugging | No | — |
| packetsize | Integer | 484–17382 | No | — |
| tcp_session_auth | Boolean | true/false | No | — |
| disable_snmp_aaa_sync | Boolean | true/false | No | — |
| source_interface_type | Choice | ethernet, loopback, mgmt, port-channel, vlan, vni | No | — |
| source_interface_id | String or Integer | ≥0 | No | — |
| enable_traps | Boolean | true/false | No | — |
| traps | Object | [see Traps section] | No | — |
| users | Array | [see Users section] | No | — |
| hosts | Array | [see Hosts section] | No | — |
| rmon_events | Array | [see RMON Events section] | No | — |

## Traps Configuration

**Parent:** `snmp`

Contains granular boolean controls for enabling/disabling trap categories:

| Category | Trap Events |
|----------|------------|
| AAA | aaa_server_state_change |
| BFD | bfd_session_down, bfd_session_up |
| Bridge | bridge_newroot, bridge_topology_change |
| Call Home | callhome_event_notify, callhome_smtp_send_fail |
| CFS | cfs_state_change_notif, cfs_merge_failure |
| Config | config_ccm_cli_running_config_changed |
| Entity | entity_mib_change, entity_cefc_mib_enable_status_notification, entity_fan_status_change, entity_module_inserted/removed/status_change, entity_power_out_change, entity_power_status_change, entity_sensor, entity_unrecognised_module |
| FC Domain | fcdomain_domain_id_not_assigned, fcdomain_fabric_change, fcdomain_new_principal_switch |
| Feature Control | feature_control_feature_op_status_change, feature_control_cisco_feat_op_status_change |
| Generic | generic_cold_start, generic_warm_start |
| HSRP | hsrp_state_change |
| License | license_notify_license_expiry, license_notify_license_expiry_warning, license_notify_licensefile_missing, license_notify_no_license_for_feature |
| Link | link_cie_link_down/up, link_cisco_xcvr_mon_status_chg, link_cmn_mac_move_notification, link_delayed_link_state_change, link_extended_link_down/up, link_link_down/up, link_cerr_disable_interface_event_rev1 |
| LLDP | lldp_rem_tables_change |
| Maintenance Mode | mmode_cse_maint_mode_change_notify, mmode_cse_normal_mode_change_notify |
| MPLS | mpls_ldp, mpls_ldp_session_down/up, mpls_vpn, mpls_vpn_vrf_max_thresh_cleared/exceeded, mpls_vpn_vrf_mid_thresh_exceeded, mpls_vpn_vrf_down/up |
| MSDP | msdp_backward_transition |
| PIM | pim_neighbor_loss |
| Port Security | port_security_access_secure_mac_violation, port_security_trunk_secure_mac_violation |
| RF | rf_redundancy_framework |
| RMON | rmon_rising_alarm, rmon_falling_alarm, rmon_hc_rising_alarm, rmon_hc_falling_alarm |
| SNMP | snmp_authentication |
| Storm Control | storm_control_cpsc_event_rev1 |
| STP | stpx_inconsistency, stpx_loop_inconsistency, stpx_root_inconsistency |
| Syslog | syslog_message_generated |
| System | sysmgr_cse_fail_sw_core_notify_extended, system_clock_change_notification |
| Upgrade | upgrade_job_status_notify, upgrade_op_notify_on_completion |
| VTP | vtp_notifs, vtp_vlan_create, vtp_vlan_delete |

All trap events are Boolean (true/false), optional, and default to unset.

## Users Configuration

**Parent:** `snmp` (array)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| name | String | — | **Yes** | — |
| groups | Array of Strings | — | No | — |
| auth_type | Choice | md5, sha, sha-256, sha-224, sha-384, sha-512 | No | — |
| auth_password | String | — | No | — |
| priv_type | Choice | des, aes-128, aes-256 | No | — |
| priv_password | String | — | No | — |
| enforce_priv | Boolean | true/false | No | — |
| localized_key | Boolean | true/false | No | — |
| localized_v2_key | Boolean | true/false | No | — |
| engine_id | String | — | No | — |
| use_ipv4acl | String | — | No | — |
| use_ipv6acl | String | — | No | — |

## Hosts Configuration

**Parent:** `snmp` (array)

| Attribute | Type | Constraints | Required | Default |
|-----------|------|-------------|----------|---------|
| host | String | — | **Yes** | — |
| udp_port | Integer | 0–65535 | No | — |
| version | Choice | v1, v2c, v3 | No | — |
| notification_type | Choice | traps, informs | No | — |
| community | String | — | No | — |
| security_level | Choice | noauth, auth, priv | No | — |
| vrf | String | — | No | — |

## RMON Events Configuration

**Parent:** `snmp` (array)

Refer to the full JSON schema for complete RMON event attributes and constraints.
