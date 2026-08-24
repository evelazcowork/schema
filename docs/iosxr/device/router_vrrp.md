# IOSXR: router_vrrp

Router Vrrp (Object)

Elements:
- interfaces

## Attributes

- **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- mac_refresh
- delay_minimum
- delay_reload
- bfd_minimum_inter...
  - **name** (`object`) **(required)** - Name (String, String)
  - **mac_refresh** (`object`) - MAC Refresh (Integer, String)
  - **delay_minimum** (`object`) - Delay Minimum (Integer, String)
  - **delay_reload** (`object`) - Delay Reload (Integer, String)
  - **bfd_minimum_interval** (`object`) - BFD Minimum Interval (Integer, String)
  - **bfd_multiplier** (`object`) - BFD Multiplier (Integer, String)
  - **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- group (required)
- version (required)
- address
- priority
- name
- text_authenticatio...
    - **group** (`object`) **(required)** - Group (Integer, String)
    - **version** (`object`) **(required)** - Version (Integer, String)
    - **address** (`object`) - Address (String, String)
    - **priority** (`object`) - Priority (Integer, String)
    - **name** (`object`) - Name (String, String)
    - **text_authentication** (`object`) - Text Authentication (String, String)
    - **secondary_addresses** (`array`) - Secondary Addresses (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **timer_advertisement_seconds** (`object`) - Timer Advertisement Seconds (Integer, String)
    - **timer_advertisement_milliseconds** (`object`) - Timer Advertisement Milliseconds (Integer, String)
    - **timer_force** (`boolean`) - Timer Force (Boolean)
    - **preempt_disable** (`boolean`) - Preempt Disable (Boolean)
    - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
    - **accept_mode_disable** (`boolean`) - Accept Mode Disable (Boolean)
    - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) - Priority Decrement (Integer, String)
    - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)
    - **bfd_fast_detect_peer_ipv4** (`object`) - BFD Fast Detect Peer Ipv4 (String, String)
    - **unicast_peer** (`object`) - Unicast Peer (String, String)
  - **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- group (required)
- accept_mode_disable
- linklocal_address
- linklocal_address_autocon...
    - **group** (`object`) **(required)** - Group (Integer, String)
    - **accept_mode_disable** (`boolean`) - Accept Mode Disable (Boolean)
    - **linklocal_address** (`object`) - Linklocal Address (String, String)
    - **linklocal_address_autoconfig** (`boolean`) - Linklocal Address Autoconfig (Boolean)
    - **bfd_fast_detect_peer_ipv6** (`object`) - BFD Fast Detect Peer IPv6 (String, String)
    - **global_addresses** (`array`) - Global Addresses (List - Object)

Elements:
- address (required)
      - **address** (`object`) **(required)** - Address (String, String)
    - **name** (`object`) - Name (String, String)
    - **preempt_delay** (`object`) - Preempt Delay (Integer, String)
    - **preempt_disable** (`boolean`) - Preempt Disable (Boolean)
    - **priority** (`object`) - Priority (Integer, String)
    - **timer_advertisement_milliseconds** (`object`) - Timer Advertisement Milliseconds (Integer, String)
    - **timer_advertisement_seconds** (`object`) - Timer Advertisement Seconds (Integer, String)
    - **timer_force** (`boolean`) - Timer Force (Boolean)
    - **unicast_peer** (`object`) - Unicast Peer (String, String)
    - **track_interfaces** (`array`) - Track Interfaces (List - Object)

Elements:
- name (required)
- priority_decrement
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) - Priority Decrement (Integer, String)
    - **track_objects** (`array`) - Track Objects (List - Object)

Elements:
- name (required)
- priority_decrement (required)
      - **name** (`object`) **(required)** - Name (String, String)
      - **priority_decrement** (`object`) **(required)** - Priority Decrement (Integer, String)