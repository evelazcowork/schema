# IOSXR: router_hsrp

Router Hsrp (Object)

Elements:
- interfaces

## Attributes

- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- use_bia
- redirects_disable
- delay_minimum
- delay_reload
- b...
  - **name** (`object`) **(required)** - Name (String, String)
  - **use_bia** (`boolean`) - Use Bia (Boolean)
  - **redirects_disable** (`boolean`) - Redirects Disable (Boolean)
  - **delay_minimum** (`object`) - Delay Minimum (Integer, String)
  - **delay_reload** (`object`) - Delay Reload (Integer, String)
  - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
  - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
  - **mac_refresh** (`object`) - MAC Refresh (Integer, String)
  - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- group (required)
- version
- address
- address_learn
- priority
- preempt_delay
- time...
    - **group** (`object`) **(required)** - Group (Integer, String)
    - **version** (`object`) - Version (Integer, String)
    - **address** (`object`) - Address (String, String)
    - **address_learn** (`boolean`) - Address Learn (Boolean)
    - **priority** (`object`) - Priority (Integer, String)
    - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
    - **timers_seconds** (`object`) - Timers Seconds (Integer, String)
    - **timers_seconds_holdtime** (`object`) - Timers Seconds Holdtime (Integer, String)
    - **timers_msec** (`object`) - Timers Msec (Integer, String)
    - **timers_msec_holdtime** (`object`) - Timers Msec Holdtime (Integer, String)
    - **mac_address** (`object`) - MAC Address (String, String)
    - **name** (`object`) - Name (String, String)
    - **bfd_fast_detect_peer_ipv4** (`object`) - BFD Fast Detect Peer Ipv4 (String, String)
    - **bfd_fast_detect_peer_interface** (`object`) - BFD Fast Detect Peer Interface (String, String)
    - **secondary_ipv4_addresses** (`array`) - Secondary Ipv4 Addresses (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
    - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
  - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- group (required)
- addresses
- linklocal_address
- linklocal_address_autoconfig
- link...
    - **group** (`object`) **(required)** - Group (Integer, String)
    - **addresses** (`array`) - Addresses (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **linklocal_address** (`object`) - Linklocal Address (String, String)
    - **linklocal_address_autoconfig** (`boolean`) - Linklocal Address Autoconfig (Boolean)
    - **linklocal_address_autoconfig_legacy** (`boolean`) - Linklocal Address Autoconfig Legacy (Boolean)
    - **priority** (`object`) - Priority (Integer, String)
    - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
    - **timers_seconds** (`object`) - Timers Seconds (Integer, String)
    - **timers_seconds_holdtime** (`object`) - Timers Seconds Holdtime (Integer, String)
    - **timers_msec** (`object`) - Timers Msec (Integer, String)
    - **timers_msec_holdtime** (`object`) - Timers Msec Holdtime (Integer, String)
    - **mac_address** (`object`) - MAC Address (String, String)
    - **name** (`object`) - Name (String, String)
    - **bfd_fast_detect_peer_ipv6** (`object`) - BFD Fast Detect Peer IPv6 (String, String)
    - **bfd_fast_detect_peer_interface** (`object`) - BFD Fast Detect Peer Interface (String, String)
    - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
    - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)