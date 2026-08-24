# IOSXR: Interface - ethernets

_Generated: 2026-08-18 11:22_

Ethernets (List - Object)

Elements:
- type (required)
- id (required)
- managed
- interface_groups
- arp_cache_limit
- arp_gratuitous_ignore
- arp_learning
- arp_timeout
- bandwidth
- bundle_id
- bundle_mode
- bundle_port_priority
- carrier_delay_down
- carrier_delay_up
- cdp
- dampening
- dampening_decay_half_life
- dampening_max_suppress_time
- dampening_restart_penalty
- dampening_reuse_threshold
- dampening_suppress_threshold
- description
- duplex
- encapsulation_dot1q_vlan
- encapsulation_dot1q_second_dot1q
- ethernet_cfm
- fec
- flow_control
- flow_monitors
- frequency_synchronization
- ipv4
- ipv6
- l2transport
- lacp_period
- lldp
- lldp_receive_disable
- lldp_tagged
- lldp_transmit_disable
- load_interval
- logging_events_link_status
- mac_address
- macsec_eap_policy
- macsec_fallback_psk_keychain
- macsec_policy
- macsec_psk_keychain
- monitor_sessions
- mpls_mtu
- mtu
- multipoint
- negotiation_auto
- negotiation_auto_allow_overrides
- point_to_point
- proxy_arp
- ptp
- rewrite_ingress_tag_pop_one
- rewrite_ingress_tag_pop_two
- speed
- service_policy_input
- service_policy_output
- shutdown
- subinterfaces
- vrf

## Attributes

- **type** (`object`) **(required)** - Type (String, String)
- **id** (`object`) **(required)** - ID (Integer, String, String)
- **managed** (`boolean`) - Managed (Boolean)
- **interface_groups** (`object`) - Interface Groups (Array, String)
- **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
- **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
- **arp_learning** (`object`) - ARP Learning (String, String)
- **arp_timeout** (`object`) - ARP Timeout (Integer, String)
- **bandwidth** (`object`) - Bandwidth (Integer, String)
- **bundle_id** (`object`) - Bundle ID (Integer, String)
- **bundle_mode** (`object`) - Bundle Mode (String, String)
- **bundle_port_priority** (`object`) - Bundle Port Priority (Integer, String)
- **carrier_delay_down** (`object`) - Carrier Delay Down (Integer, String)
- **carrier_delay_up** (`object`) - Carrier Delay Up (Integer, String)
- **cdp** (`boolean`) - CDP (Boolean)
- **dampening** (`boolean`) - Dampening (Boolean)
- **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
- **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
- **dampening_restart_penalty** (`object`) - Dampening Restart Penalty (Integer, String)
- **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
- **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
- **description** (`object`) - Description (String, String)
- **duplex** (`object`) - Duplex (String, String)
- **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
- **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
- **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
  - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
  - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
  - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
    - **hold_off** (`object`) - Hold Off (Integer, String)
    - **log_changes** (`boolean`) - Log Changes (Boolean)
    - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
    - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
  - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
    - **cos** (`object`) - CoS (Integer, String)
    - **domain** (`object`) **(required)** - Domain (String, String)
    - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
      - **aggregate** (`boolean`) - Aggregate (Boolean)
      - **priority_cos_range_from** (`object`) - Priority CoS Range From (Integer, String)
      - **priority_cos_range_to** (`object`) - Priority CoS Range To (Integer, String)
      - **priority_cos_values** (`object`) - Priority CoS Values (Array, String)
    - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
    - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
    - **service** (`object`) **(required)** - Service (String, String)
    - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
      - **mac_address** (`object`) - MAC Address (String, String)
      - **mep_id** (`object`) - Mep ID (Integer, String)
      - **profile** (`object`) **(required)** - Profile (String, String)
- **fec** (`object`) - FEC (String, String)
- **flow_control** (`object`) - Flow Control (String, String)
- **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
  - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
    - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
    - **sampler_map** (`object`) - Sampler Map (String, String)
    - **direction** (`object`) **(required)** - Direction (String, String)
  - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
    - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
    - **sampler_map** (`object`) - Sampler Map (String, String)
    - **direction** (`object`) **(required)** - Direction (String, String)
- **frequency_synchronization** (`object`) - Frequency Synchronization (Object)

Elements:
- enabled
- priority
- quality_receive
- quality_transmit
- selection_inpu...
  - **enabled** (`boolean`) - Enabled (Boolean)
  - **priority** (`object`) - Priority (Integer, String)
  - **quality_receive** (`object`) - Quality Receive (Object)

Elements:
- mode
- level
- highest_level
- lowest_level
- option
- generation
    - **mode** (`object`) - Mode (String, String)
    - **level** (`object`) - Level (String, String)
    - **highest_level** (`object`) - Highest Level (String, String)
    - **lowest_level** (`object`) - Lowest Level (String, String)
    - **option** (`object`) - Option (Integer, String)
    - **generation** (`object`) - Generation (Integer, String)
  - **quality_transmit** (`object`) - Quality Transmit (Object)

Elements:
- mode
- level
- highest_level
- lowest_level
- option
- generation
    - **mode** (`object`) - Mode (String, String)
    - **level** (`object`) - Level (String, String)
    - **highest_level** (`object`) - Highest Level (String, String)
    - **lowest_level** (`object`) - Lowest Level (String, String)
    - **option** (`object`) - Option (Integer, String)
    - **generation** (`object`) - Generation (Integer, String)
  - **selection_input** (`boolean`) - Selection Input (Boolean)
  - **ssm_disable** (`boolean`) - Ssm Disable (Boolean)
  - **time_of_day_priority** (`object`) - Time Of Day Priority (Integer, String)
  - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
- **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
  - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **compress** (`object`) - Compress (Integer, String)
    - **hardware_count** (`boolean`) - Hardware Count (Boolean)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **compress** (`object`) - Compress (Integer, String)
    - **hardware_count** (`boolean`) - Hardware Count (Boolean)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **address** (`object`) - Address (String, String)
  - **mask** (`object`) - Mask (String, String)
  - **algorithm** (`object`) - Algorithm (Integer, String)
  - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
  - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **vrf** (`object`) **(required)** - VRF (String, String)
  - **mask_reply** (`boolean`) - Mask Reply (Boolean)
  - **mtu** (`object`) - MTU (Integer, String)
  - **point_to_point** (`boolean`) - Point To Point (Boolean)
  - **redirects** (`boolean`) - Redirects (Boolean)
  - **route_tag** (`object`) - Route Tag (Integer, String)
  - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
    - **address** (`object`) **(required)** - Address (String, String)
    - **mask** (`object`) **(required)** - Mask (String, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
  - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **unnumbered** (`object`) - Unnumbered (String, String)
  - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
  - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
  - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
- **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
  - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **compress** (`object`) - Compress (Integer, String)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
    - **acl** (`object`) - ACL (String, String)
    - **compress** (`object`) - Compress (Integer, String)
    - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
  - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
    - **address** (`object`) **(required)** - Address (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
    - **zone** (`object`) - Zone (String, String)
  - **autoconfig** (`boolean`) - Autoconfig (Boolean)
  - **dhcp** (`boolean`) - DHCP (Boolean)
  - **enable** (`boolean`) - Enable (Boolean)
  - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
    - **address** (`object`) **(required)** - Address (String, String)
    - **length** (`object`) **(required)** - Length (Integer, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **route_tag** (`object`) - Route Tag (Integer, String)
    - **zone** (`object`) - Zone (String, String)
  - **link_local_address** (`object`) - Link Local Address (String, String)
  - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
  - **link_local_zone** (`object`) - Link Local Zone (String, String)
  - **mtu** (`object`) - MTU (Integer, String)
  - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
  - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
  - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
  - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
  - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
  - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
  - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
  - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
  - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
  - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
  - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
  - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
  - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
  - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
  - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
  - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
  - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
  - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
  - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
  - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
- **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
- encapsulation_dot1q_second_dot1q
- encapsulation_dot1q_vlan
  - **enable** (`boolean`) - Enable (Boolean)
  - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
  - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
- **lacp_period** (`object`) - Lacp Period (Integer, String, String)
- **lldp** (`boolean`) - LLDP (Boolean)
- **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
- **lldp_tagged** (`boolean`) - LLDP Tagged (Boolean)
- **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
- **load_interval** (`object`) - Load Interval (Integer, String)
- **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
- **mac_address** (`object`) - MAC Address (String, String)
- **macsec_eap_policy** (`object`) - Macsec EAP Policy (String, String)
- **macsec_fallback_psk_keychain** (`object`) - Macsec Fallback Psk Keychain (String, String)
- **macsec_policy** (`object`) - Macsec Policy (String, String)
- **macsec_psk_keychain** (`object`) - Macsec Psk Keychain (String, String)
- **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
  - **name** (`object`) **(required)** - Name (String, String)
  - **direction** (`object`) - Direction (String, String)
  - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
  - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
  - **mirror_first** (`object`) - Mirror First (Integer, String)
  - **mirror_interval** (`object`) - Mirror Interval (String, String)
  - **port_level** (`boolean`) - Port Level (Boolean)
  - **type** (`object`) - Type (String, String)
- **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
- **mtu** (`object`) - MTU (Integer, String)
- **multipoint** (`boolean`) - Multipoint (Boolean)
- **negotiation_auto** (`boolean`) - Negotiation Auto (Boolean)
- **negotiation_auto_allow_overrides** (`boolean`) - Negotiation Auto Allow Overrides (Boolean)
- **point_to_point** (`boolean`) - Point To Point (Boolean)
- **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
- **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
  - **enable** (`boolean`) - Enable (Boolean)
  - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
  - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
  - **announce_interval** (`object`) - Announce Interval (Integer, String)
  - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
  - **clock_operation** (`object`) - Clock Operation (String, String)
  - **cos** (`object`) - CoS (Integer, String)
  - **cos_event** (`object`) - CoS Event (Integer, String)
  - **cos_general** (`object`) - CoS General (Integer, String)
  - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
  - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
  - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
  - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
  - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
  - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
  - **dscp** (`object`) - DSCP (Integer, String)
  - **dscp_event** (`object`) - DSCP Event (Integer, String)
  - **dscp_general** (`object`) - DSCP General (Integer, String)
  - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
    - **domain** (`object`) - Domain (Integer, String)
    - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
      - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
      - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
      - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
        - **class_from** (`object`) **(required)** - Class From (Integer, String)
        - **class_to** (`object`) **(required)** - Class To (Integer, String)
      - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
    - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
      - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
      - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
      - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
        - **class_from** (`object`) **(required)** - Class From (Integer, String)
        - **class_to** (`object`) **(required)** - Class To (Integer, String)
      - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
      - **priority1** (`object`) - Priority1 (Integer, String)
      - **priority2** (`object`) - Priority2 (Integer, String)
    - **profile** (`object`) - Profile (String, String)
  - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
  - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
  - **local_priority** (`object`) - Local Priority (Integer, String)
  - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
    - **address** (`object`) **(required)** - Address (String, String)
    - **clock_class** (`object`) - Clock Class (Integer, String)
    - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
    - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
    - **multicast** (`object`) - Multicast (String, String)
    - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
    - **priority** (`object`) - Priority (Integer, String)
  - **multicast** (`object`) - Multicast (String, String)
  - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
  - **port_state** (`object`) - Port State (String, String)
  - **profile** (`object`) - Profile (String, String)
  - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
    - **address** (`object`) **(required)** - Address (String, String)
    - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
  - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
  - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
  - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
  - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
  - **sync_interval** (`object`) - Sync Interval (Integer, String)
  - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
  - **transport** (`object`) - Transport (String, String)
  - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
- **rewrite_ingress_tag_pop_one** (`boolean`) - Rewrite Ingress Tag Pop One (Boolean)
- **rewrite_ingress_tag_pop_two** (`boolean`) - Rewrite Ingress Tag Pop Two (Boolean)
- **speed** (`object`) - Speed (String, String)
- **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
  - **name** (`object`) - Name (String, String)
- **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
  - **name** (`object`) - Name (String, String)
- **shutdown** (`boolean`) - Shutdown (Boolean)
- **subinterfaces** (`array`) - Subinterfaces (List - Object)

Elements:
- id (required)
- interface_groups
- arp_cache_limit
- arp_gratuitous_ignore
- ...
  - **id** (`object`) **(required)** - ID (String, String)
  - **interface_groups** (`object`) - Interface Groups (Array, String)
  - **arp_cache_limit** (`object`) - ARP Cache Limit (Integer, String)
  - **arp_gratuitous_ignore** (`boolean`) - ARP Gratuitous Ignore (Boolean)
  - **arp_learning** (`object`) - ARP Learning (String, String)
  - **arp_timeout** (`object`) - ARP Timeout (Integer, String)
  - **bandwidth** (`object`) - Bandwidth (Integer, String)
  - **cdp** (`boolean`) - CDP (Boolean)
  - **dampening** (`boolean`) - Dampening (Boolean)
  - **dampening_decay_half_life** (`object`) - Dampening Decay Half Life (Integer, String)
  - **dampening_max_suppress_time** (`object`) - Dampening Max Suppress Time (Integer, String)
  - **dampening_reuse_threshold** (`object`) - Dampening Reuse Threshold (Integer, String)
  - **dampening_suppress_threshold** (`object`) - Dampening Suppress Threshold (Integer, String)
  - **description** (`object`) - Description (String, String)
  - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
  - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
  - **ethernet_cfm** (`object`) - Ethernet Cfm (Object)

Elements:
- ais_transmission_up_cos
- ais_transmission_up_interval
- bandwidth_notifications
- me...
    - **ais_transmission_up_cos** (`object`) - Ais Transmission Up CoS (Integer, String)
    - **ais_transmission_up_interval** (`object`) - Ais Transmission Up Interval (String, String)
    - **bandwidth_notifications** (`object`) - Bandwidth Notifications (Object)

Elements:
- hold_off
- log_changes
- loss_threshold
- wait_to_restore
      - **hold_off** (`object`) - Hold Off (Integer, String)
      - **log_changes** (`boolean`) - Log Changes (Boolean)
      - **loss_threshold** (`object`) - Loss Threshold (Integer, String)
      - **wait_to_restore** (`object`) - Wait To Restore (Integer, String)
    - **mep_domains** (`array`) - Mep Domains (List - Object)

Elements:
- cos
- domain (required)
- loss_measurement_counters
- mep_id (required)
- propa...
      - **cos** (`object`) - CoS (Integer, String)
      - **domain** (`object`) **(required)** - Domain (String, String)
      - **loss_measurement_counters** (`object`) - Loss Measurement Counters (Object)

Elements:
- aggregate
- priority_cos_range_from
- priority_cos_range_to
- priority_c...
        - **aggregate** (`boolean`) - Aggregate (Boolean)
        - **priority_cos_range_from** (`object`) - Priority CoS Range From (Integer, String)
        - **priority_cos_range_to** (`object`) - Priority CoS Range To (Integer, String)
        - **priority_cos_values** (`object`) - Priority CoS Values (Array, String)
      - **mep_id** (`object`) **(required)** - Mep ID (Integer, String)
      - **propagate_remote_status** (`boolean`) - Propagate Remote Status (Boolean)
      - **service** (`object`) **(required)** - Service (String, String)
      - **sla_operation_profiles** (`array`) - Sla Operation Profiles (List - Object)

Elements:
- mac_address
- mep_id
- profile (required)
        - **mac_address** (`object`) - MAC Address (String, String)
        - **mep_id** (`object`) - Mep ID (Integer, String)
        - **profile** (`object`) **(required)** - Profile (String, String)
  - **flow_monitors** (`object`) - Flow Monitors (Object)

Elements:
- ipv4
- ipv6
    - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
      - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
      - **sampler_map** (`object`) - Sampler Map (String, String)
      - **direction** (`object`) **(required)** - Direction (String, String)
    - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- monitor_map (required)
- sampler_map
- direction (required)
      - **monitor_map** (`object`) **(required)** - Monitor Map (String, String)
      - **sampler_map** (`object`) - Sampler Map (String, String)
      - **direction** (`object`) **(required)** - Direction (String, String)
  - **ipv4** (`object`) - Ipv4 (Object)

Elements:
- access_group_egress
- access_group_ingress
- address
- mask
- algorithm
- forwarding_enable
-...
    - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
      - **acl** (`object`) - ACL (String, String)
      - **compress** (`object`) - Compress (Integer, String)
      - **hardware_count** (`boolean`) - Hardware Count (Boolean)
      - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
    - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- hardware_count
- interface_statistics
      - **acl** (`object`) - ACL (String, String)
      - **compress** (`object`) - Compress (Integer, String)
      - **hardware_count** (`boolean`) - Hardware Count (Boolean)
      - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
    - **address** (`object`) - Address (String, String)
    - **mask** (`object`) - Mask (String, String)
    - **algorithm** (`object`) - Algorithm (Integer, String)
    - **forwarding_enable** (`boolean`) - Forwarding Enable (Boolean)
    - **helper_addresses** (`array`) - Helper Addresses (List - Object)

Elements:
- address (required)
- vrf (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **vrf** (`object`) **(required)** - VRF (String, String)
    - **mask_reply** (`boolean`) - Mask Reply (Boolean)
    - **mtu** (`object`) - MTU (Integer, String)
    - **point_to_point** (`boolean`) - Point To Point (Boolean)
    - **redirects** (`boolean`) - Redirects (Boolean)
    - **route_tag** (`object`) - Route Tag (Integer, String)
    - **secondaries** (`array`) - Secondaries (List - Object)

Elements:
- address (required)
- mask (required)
- algorithm
- route_tag
      - **address** (`object`) **(required)** - Address (String, String)
      - **mask** (`object`) **(required)** - Mask (String, String)
      - **algorithm** (`object`) - Algorithm (Integer, String)
      - **route_tag** (`object`) - Route Tag (Integer, String)
    - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
    - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
    - **unnumbered** (`object`) - Unnumbered (String, String)
    - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
    - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
    - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
    - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
  - **ipv6** (`object`) - IPv6 (Object)

Elements:
- access_group_egress
- access_group_ingress
- addresses
- autoconfig
- dhcp
- enable
- eui64_a...
    - **access_group_egress** (`object`) - Access Group Egress (Object)

Elements:
- acl
- compress
- interface_statistics
      - **acl** (`object`) - ACL (String, String)
      - **compress** (`object`) - Compress (Integer, String)
      - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
    - **access_group_ingress** (`object`) - Access Group Ingress (Object)

Elements:
- acl
- compress
- interface_statistics
      - **acl** (`object`) - ACL (String, String)
      - **compress** (`object`) - Compress (Integer, String)
      - **interface_statistics** (`boolean`) - Interface Statistics (Boolean)
    - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (Integer, String)
      - **algorithm** (`object`) - Algorithm (Integer, String)
      - **route_tag** (`object`) - Route Tag (Integer, String)
      - **zone** (`object`) - Zone (String, String)
    - **autoconfig** (`boolean`) - Autoconfig (Boolean)
    - **dhcp** (`boolean`) - DHCP (Boolean)
    - **enable** (`boolean`) - Enable (Boolean)
    - **eui64_addresses** (`array`) - Eui64 Addresses (List - Object)

Elements:
- address (required)
- length (required)
- algorithm
- route_tag
- zone
      - **address** (`object`) **(required)** - Address (String, String)
      - **length** (`object`) **(required)** - Length (Integer, String)
      - **algorithm** (`object`) - Algorithm (Integer, String)
      - **route_tag** (`object`) - Route Tag (Integer, String)
      - **zone** (`object`) - Zone (String, String)
    - **link_local_address** (`object`) - Link Local Address (String, String)
    - **link_local_route_tag** (`object`) - Link Local Route Tag (Integer, String)
    - **link_local_zone** (`object`) - Link Local Zone (String, String)
    - **mtu** (`object`) - MTU (Integer, String)
    - **nd_cache_limit** (`object`) - ND Cache Limit (Integer, String)
    - **nd_dad_attempts** (`object`) - ND Dad Attempts (Integer, String)
    - **nd_managed_config_flag** (`boolean`) - ND Managed Config Flag (Boolean)
    - **nd_ns_interval** (`object`) - ND Ns Interval (Integer, String)
    - **nd_other_config_flag** (`boolean`) - ND Other Config Flag (Boolean)
    - **nd_prefix_default_no_adv** (`boolean`) - ND Prefix Default No Adv (Boolean)
    - **nd_prefix_default_no_autoconfig** (`boolean`) - ND Prefix Default No Autoconfig (Boolean)
    - **nd_ra_interval_max** (`object`) - ND RA Interval Max (Integer, String)
    - **nd_ra_interval_min** (`object`) - ND RA Interval Min (Integer, String)
    - **nd_ra_lifetime** (`object`) - ND RA Lifetime (Integer, String)
    - **nd_reachable_time** (`object`) - ND Reachable Time (Integer, String)
    - **nd_redirects** (`boolean`) - ND Redirects (Boolean)
    - **nd_suppress_ra** (`boolean`) - ND Suppress RA (Boolean)
    - **nd_unicast_ra** (`boolean`) - ND Unicast RA (Boolean)
    - **tcp_mss_adjust** (`boolean`) - Tcp Mss Adjust (Boolean)
    - **ttl_propagate_disable** (`boolean`) - TTL Propagate Disable (Boolean)
    - **unreachables_disable** (`boolean`) - Unreachables Disable (Boolean)
    - **verify_unicast_source_reachable_via_allow_default** (`boolean`) - Verify Unicast Source Reachable Via Allow Default (Boolean)
    - **verify_unicast_source_reachable_via_allow_self_ping** (`boolean`) - Verify Unicast Source Reachable Via Allow Self Ping (Boolean)
    - **verify_unicast_source_reachable_via** (`object`) - Verify Unicast Source Reachable Via (String, String)
  - **l2transport** (`object`) - L2Transport (Object)

Elements:
- enable
- encapsulation_dot1q_second_dot1q
- encapsulation_dot1q_vlan
    - **enable** (`boolean`) - Enable (Boolean)
    - **encapsulation_dot1q_second_dot1q** (`object`) - Encapsulation Dot1Q Second Dot1Q (Integer, String)
    - **encapsulation_dot1q_vlan** (`object`) - Encapsulation Dot1Q Vlan (Integer, String)
  - **lldp** (`boolean`) - LLDP (Boolean)
  - **lldp_receive_disable** (`boolean`) - LLDP Receive Disable (Boolean)
  - **lldp_tagged** (`boolean`) - LLDP Tagged (Boolean)
  - **lldp_transmit_disable** (`boolean`) - LLDP Transmit Disable (Boolean)
  - **load_interval** (`object`) - Load Interval (Integer, String)
  - **logging_events_link_status** (`boolean`) - Logging Events Link Status (Boolean)
  - **macsec_eap_policy** (`object`) - Macsec EAP Policy (String, String)
  - **macsec_fallback_psk_keychain** (`object`) - Macsec Fallback Psk Keychain (String, String)
  - **macsec_policy** (`object`) - Macsec Policy (String, String)
  - **macsec_psk_keychain** (`object`) - Macsec Psk Keychain (String, String)
  - **monitor_sessions** (`array`) - Monitor Sessions (List - Object)

Elements:
- name (required)
- direction
- ipv4_acl
- ipv6_acl
- mirror_first
- mirror_...
    - **name** (`object`) **(required)** - Name (String, String)
    - **direction** (`object`) - Direction (String, String)
    - **ipv4_acl** (`object`) - Ipv4 ACL (String, String)
    - **ipv6_acl** (`object`) - IPv6 ACL (String, String)
    - **mirror_first** (`object`) - Mirror First (Integer, String)
    - **mirror_interval** (`object`) - Mirror Interval (String, String)
    - **port_level** (`boolean`) - Port Level (Boolean)
    - **type** (`object`) - Type (String, String)
  - **mpls_mtu** (`object`) - Mpls MTU (Integer, String)
  - **mtu** (`object`) - MTU (Integer, String)
  - **multipoint** (`boolean`) - Multipoint (Boolean)
  - **point_to_point** (`boolean`) - Point To Point (Boolean)
  - **proxy_arp** (`boolean`) - Proxy ARP (Boolean)
  - **ptp** (`object`) - PTP (Object)

Elements:
- enable
- announce_frequency
- announce_grant_duration
- announce_interval
- announce_timeout
-...
    - **enable** (`boolean`) - Enable (Boolean)
    - **announce_frequency** (`object`) - Announce Frequency (Integer, String)
    - **announce_grant_duration** (`object`) - Announce Grant Duration (Integer, String)
    - **announce_interval** (`object`) - Announce Interval (Integer, String)
    - **announce_timeout** (`object`) - Announce Timeout (Integer, String)
    - **clock_operation** (`object`) - Clock Operation (String, String)
    - **cos** (`object`) - CoS (Integer, String)
    - **cos_event** (`object`) - CoS Event (Integer, String)
    - **cos_general** (`object`) - CoS General (Integer, String)
    - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
    - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
    - **delay_request_frequency** (`object`) - Delay Request Frequency (Integer, String)
    - **delay_request_interval** (`object`) - Delay Request Interval (Integer, String)
    - **delay_response_grant_duration** (`object`) - Delay Response Grant Duration (Integer, String)
    - **delay_response_timeout** (`object`) - Delay Response Timeout (Integer, String)
    - **dscp** (`object`) - DSCP (Integer, String)
    - **dscp_event** (`object`) - DSCP Event (Integer, String)
    - **dscp_general** (`object`) - DSCP General (Integer, String)
    - **interop** (`object`) - Interop (Object)

Elements:
- domain
- egress_conversion
- ingress_conversion
- profile
      - **domain** (`object`) - Domain (Integer, String)
      - **egress_conversion** (`object`) - Egress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log_...
        - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
        - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
        - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
          - **class_from** (`object`) **(required)** - Class From (Integer, String)
          - **class_to** (`object`) **(required)** - Class To (Integer, String)
        - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
        - **priority1** (`object`) - Priority1 (Integer, String)
        - **priority2** (`object`) - Priority2 (Integer, String)
      - **ingress_conversion** (`object`) - Ingress Conversion (Object)

Elements:
- clock_accuracy
- clock_class_default
- clock_class_mappings
- offset_scaled_log...
        - **clock_accuracy** (`object`) - Clock Accuracy (Integer, String)
        - **clock_class_default** (`object`) - Clock Class Default (Integer, String)
        - **clock_class_mappings** (`array`) - Clock Class Mappings (List - Object)

Elements:
- class_from (required)
- class_to (required)
          - **class_from** (`object`) **(required)** - Class From (Integer, String)
          - **class_to** (`object`) **(required)** - Class To (Integer, String)
        - **offset_scaled_log_variance** (`object`) - Offset Scaled Log Variance (Integer, String)
        - **priority1** (`object`) - Priority1 (Integer, String)
        - **priority2** (`object`) - Priority2 (Integer, String)
      - **profile** (`object`) - Profile (String, String)
    - **ipv4_ttl** (`object`) - Ipv4 TTL (Integer, String)
    - **ipv6_hop_limit** (`object`) - IPv6 Hop Limit (Integer, String)
    - **local_priority** (`object`) - Local Priority (Integer, String)
    - **masters** (`array`) - Masters (List - Object)

Elements:
- address (required)
- clock_class
- delay_asymmetry_unit
- delay_asymmetry_value
- m...
      - **address** (`object`) **(required)** - Address (String, String)
      - **clock_class** (`object`) - Clock Class (Integer, String)
      - **delay_asymmetry_unit** (`object`) - Delay Asymmetry Unit (String, String)
      - **delay_asymmetry_value** (`object`) - Delay Asymmetry Value (Integer, String)
      - **multicast** (`object`) - Multicast (String, String)
      - **non_negotiated** (`boolean`) - Non Negotiated (Boolean)
      - **priority** (`object`) - Priority (Integer, String)
    - **multicast** (`object`) - Multicast (String, String)
    - **multicast_target_address** (`object`) - Multicast Target Address (String, String)
    - **port_state** (`object`) - Port State (String, String)
    - **profile** (`object`) - Profile (String, String)
    - **slaves** (`array`) - Slaves (List - Object)

Elements:
- address (required)
- non_negotiated (required)
      - **address** (`object`) **(required)** - Address (String, String)
      - **non_negotiated** (`boolean`) **(required)** - Non Negotiated (Boolean)
    - **source_ipv4_address** (`object`) - Source Ipv4 Address (String, String, String)
    - **source_ipv6_address** (`object`) - Source IPv6 Address (String, String, String)
    - **sync_frequency** (`object`) - Sync Frequency (Integer, String)
    - **sync_grant_duration** (`object`) - Sync Grant Duration (Integer, String)
    - **sync_interval** (`object`) - Sync Interval (Integer, String)
    - **sync_timeout** (`object`) - Sync Timeout (Integer, String)
    - **transport** (`object`) - Transport (String, String)
    - **unicast_grant_invalid_request** (`object`) - Unicast Grant Invalid Request (String, String)
  - **rewrite_ingress_tag_pop_one** (`boolean`) - Rewrite Ingress Tag Pop One (Boolean)
  - **rewrite_ingress_tag_pop_two** (`boolean`) - Rewrite Ingress Tag Pop Two (Boolean)
  - **service_policy_input** (`array`) - Service Policy Input (List - Object)

Elements:
- name
    - **name** (`object`) - Name (String, String)
  - **service_policy_output** (`array`) - Service Policy Output (List - Object)

Elements:
- name
    - **name** (`object`) - Name (String, String)
  - **shutdown** (`boolean`) - Shutdown (Boolean)
  - **vrf** (`object`) - VRF (String, String)
- **vrf** (`object`) - VRF (String, String)