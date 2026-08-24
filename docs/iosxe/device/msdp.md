# IOSXE: msdp

Msdp (Object)

Elements:
- originator_id_interface_type
- originator_id_interface_id
- passwords
- peers
- vrfs

## Attributes

- **originator_id_interface_type** (`object`) - Originator ID Interface Type (String, String)
- **originator_id_interface_id** (`object`) - Originator ID Interface ID (String, Integer)
- **passwords** (`array`) - Passwords (List - Object)

Elements:
- host (required)
- encryption
- password (required)
  - **host** (`object`) **(required)** - Host (String, String)
  - **encryption** (`object`) - Encryption (Integer, String)
  - **password** (`string`) **(required)** - Password (String)
- **peers** (`array`) - Peers (List - Object)

Elements:
- host (required)
- remote_as
- connect_source_interface_type
- connect_source_interfac...
  - **host** (`object`) **(required)** - Host (String, String)
  - **remote_as** (`object`) - Remote AS (Integer, String)
  - **connect_source_interface_type** (`object`) - Connect Source Interface Type (String, String)
  - **connect_source_interface_id** (`object`) - Connect Source Interface ID (String, Integer)
- **vrfs** (`array`) - VRFs (List - Object)

Elements:
- vrf (required)
- originator_id_interface_type
- originator_id_interface_id
- passwords...
  - **vrf** (`string`) **(required)** - VRF (String)
  - **originator_id_interface_type** (`object`) - Originator ID Interface Type (String, String)
  - **originator_id_interface_id** (`object`) - Originator ID Interface ID (String, Integer)
  - **passwords** (`array`) - Passwords (List - Object)

Elements:
- host (required)
- encryption
- password (required)
    - **host** (`object`) **(required)** - Host (String, String)
    - **encryption** (`object`) - Encryption (Integer, String)
    - **password** (`string`) **(required)** - Password (String)
  - **peers** (`array`) - Peers (List - Object)

Elements:
- host (required)
- remote_as
- connect_source_interface_type
- connect_source_interfac...
    - **host** (`object`) **(required)** - Host (String, String)
    - **remote_as** (`object`) - Remote AS (Integer, String)
    - **connect_source_interface_type** (`object`) - Connect Source Interface Type (String, String)
    - **connect_source_interface_id** (`object`) - Connect Source Interface ID (String, Integer)