# IOSXE: nat

Nat (Object)

Elements:
- inside_source_interfaces

## Attributes

- **inside_source_interfaces** (`array`) - Inside Source Interfaces (List - Object)

Elements:
- id (required)
- interfaces
  - **id** (`object`) **(required)** - ID (Integer, String)
  - **interfaces** (`array`) - Interfaces (List - Object)

Elements:
- interface_type (required)
- interface_id
- overload
    - **interface_type** (`object`) **(required)** - Interface Type (String, String)
    - **interface_id** (`object`) - Interface ID (String, Integer)
    - **overload** (`boolean`) - Overload (Boolean)