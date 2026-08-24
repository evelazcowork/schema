# IOSXE: community_lists

Community Lists (Object)

Elements:
- expanded
- standard

## Attributes

- **expanded** (`array`) - Expanded (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- action (required)
- regex (required)
    - **action** (`object`) **(required)** - Action (String, String)
    - **regex** (`string`) **(required)** - Regex (String)
- **standard** (`array`) - Standard (List - Object)

Elements:
- name (required)
- entries
  - **name** (`string`) **(required)** - Name (String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- action (required)
- communities (required)
    - **action** (`object`) **(required)** - Action (String, String)
    - **communities** (`object`) **(required)** - Communities (Array, String)