# IOSXR: vty_pools

Vty Pools (Object)

Elements:
- default
- eem
- user_defined

## Attributes

- **default** (`object`) - Default (Object)

Elements:
- from_number
- line_template
- to_number
  - **from_number** (`object`) - From Number (Integer, String)
  - **line_template** (`object`) - Line Template (String, String)
  - **to_number** (`object`) - To Number (Integer, String)
- **eem** (`object`) - Eem (Object)

Elements:
- from_number
- line_template
- to_number
  - **from_number** (`object`) - From Number (Integer, String)
  - **line_template** (`object`) - Line Template (String, String)
  - **to_number** (`object`) - To Number (Integer, String)
- **user_defined** (`array`) - User Defined (List - Object)

Elements:
- name (required)
- from_number
- line_template
- to_number
  - **name** (`object`) **(required)** - Name (String, String)
  - **from_number** (`object`) - From Number (Integer, Integer, String)
  - **line_template** (`object`) - Line Template (String, String)
  - **to_number** (`object`) - To Number (Integer, Integer, String)