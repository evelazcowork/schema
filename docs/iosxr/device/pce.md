# IOSXR: pce

Pce (Object)

Elements:
- address_ipv4
- address_ipv6
- api_authentication_digest
- api_sibling_ipv4
- api_users
- peer_filter_ipv4_access_list
- state_sync_ipv4s

## Attributes

- **address_ipv4** (`object`) - Address Ipv4 (String, String)
- **address_ipv6** (`object`) - Address IPv6 (String, String)
- **api_authentication_digest** (`boolean`) - Api Authentication Digest (Boolean)
- **api_sibling_ipv4** (`object`) - Api Sibling Ipv4 (String, String)
- **api_users** (`array`) - Api Users (List - Object)

Elements:
- user_name (required)
- password_encrypted
  - **user_name** (`object`) **(required)** - User Name (String, String)
  - **password_encrypted** (`object`) - Password Encrypted (String, String)
- **peer_filter_ipv4_access_list** (`object`) - Peer Filter Ipv4 Access List (String, String)
- **state_sync_ipv4s** (`array`) - State Sync Ipv4S (List - Object)

Elements:
- address (required)
  - **address** (`object`) **(required)** - Address (String, String)