# IOSXR: prefix_lists

Prefix Lists (Object)

Elements:
- ipv4
- ipv6

## Attributes

- **ipv4** (`array`) - Ipv4 (List - Object)

Elements:
- name (required)
- entries
  - **name** (`object`) **(required)** - Name (String, String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- action
- exact_length
- length
- max_length
- min_length
- pr...
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **action** (`object`) - Action (String, String)
    - **exact_length** (`object`) - Exact Length (Integer, String)
    - **length** (`object`) - Length (Integer, String)
    - **max_length** (`object`) - Max Length (Integer, String)
    - **min_length** (`object`) - Min Length (Integer, String)
    - **prefix** (`object`) - Prefix (String, String)
    - **remark** (`object`) - Remark (String, String)
- **ipv6** (`array`) - IPv6 (List - Object)

Elements:
- name (required)
- entries
  - **name** (`object`) **(required)** - Name (String, String)
  - **entries** (`array`) - Entries (List - Object)

Elements:
- sequence (required)
- action
- exact_length
- length
- max_length
- min_length
- pr...
    - **sequence** (`object`) **(required)** - Sequence (Integer, String)
    - **action** (`object`) - Action (String, String)
    - **exact_length** (`object`) - Exact Length (Integer, String)
    - **length** (`object`) - Length (Integer, String)
    - **max_length** (`object`) - Max Length (Integer, String)
    - **min_length** (`object`) - Min Length (Integer, String)
    - **prefix** (`object`) - Prefix (String, String)
    - **remark** (`object`) - Remark (String, String)
    - **zone** (`object`) - Zone (Integer, String)