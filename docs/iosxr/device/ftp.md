# IOSXR: ftp

Ftp (Object)

Elements:
- client

## Attributes

- **client** (`object`) - Client (Object)

Elements:
- vrfs
  - **vrfs** (`array`) - VRFs (List - Object)

Elements:
- name (required)
- anonymous_password
- passive
- password
- password_type
- source_int...
    - **name** (`object`) **(required)** - Name (String, String)
    - **anonymous_password** (`object`) - Anonymous Password (String, String)
    - **passive** (`boolean`) - Passive (Boolean)
    - **password** (`object`) - Password (String, String)
    - **password_type** (`object`) - Password Type (Integer, String)
    - **source_interface** (`object`) - Source Interface (String, String)
    - **username** (`object`) - Username (String, String)