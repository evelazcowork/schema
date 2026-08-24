# IOSXR: control_plane

Control Plane (Object)

Elements:
- management_plane

## Attributes

- **management_plane** (`object`) - Management Plane (Object)

Elements:
- inband
- out_of_band
  - **inband** (`object`) - Inband (Object)

Elements:
- interfaces
- interfaces_all
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
      - **name** (`object`) **(required)** - Name (String, String)
      - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
    - **interfaces_all** (`object`) - Interfaces All (Object)

Elements:
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
      - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
  - **out_of_band** (`object`) - Out Of Band (Object)

Elements:
- inband_behavior
- interfaces
- interfaces_all
- vrf
    - **inband_behavior** (`boolean`) - Inband Behavior (Boolean)
    - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- name (required)
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
      - **name** (`object`) **(required)** - Name (String, String)
      - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
    - **interfaces_all** (`object`) - Interfaces All (Object)

Elements:
- all
- http
- netconf
- snmp
- ssh
- telnet
- tftp
- xml
      - **all** (`array`) - All (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **http** (`array`) - Http (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **netconf** (`array`) - Netconf (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **snmp** (`array`) - SNMP (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **ssh** (`array`) - SSH (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **telnet** (`array`) - Telnet (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **tftp** (`array`) - Tftp (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
      - **xml** (`array`) - Xml (List - Object)

Elements:
- address (required)
- length (required)
        - **address** (`object`) **(required)** - Address (String, String, String)
        - **length** (`object`) **(required)** - Length (Integer, String, String)
    - **vrf** (`object`) - VRF (String, String)