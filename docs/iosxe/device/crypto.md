# IOSXE: crypto

Crypto (Object)

Elements:
- ipsec_profiles
- ipsec_transform_sets
- ikev2
- pki
- engine

## Attributes

- **ipsec_profiles** (`array`) - Ipsec Profiles (List - Object)

Elements:
- name (required)
- set_ikev2_profile
- set_isakmp_profile
- set_pfs_group
- s...
  - **name** (`string`) **(required)** - Name (String)
  - **set_ikev2_profile** (`string`) - Set Ikev2 Profile (String)
  - **set_isakmp_profile** (`string`) - Set Isakmp Profile (String)
  - **set_pfs_group** (`object`) - Set Pfs Group (String, String)
  - **set_security_association_lifetime_seconds** (`object`) - Set Security Association Lifetime Seconds (Integer, String)
  - **set_security_association_lifetime_seconds_legacy** (`object`) - Set Security Association Lifetime Seconds Legacy (Integer, String)
  - **set_transform_set** (`array`) - Set Transform Set (List - String)
- **ipsec_transform_sets** (`array`) - Ipsec Transform Sets (List - Object)

Elements:
- name (required)
- esp (required)
- esp_hmac (required)
- mode_tunnel
  - **name** (`string`) **(required)** - Name (String)
  - **esp** (`object`) **(required)** - Esp (String, String)
  - **esp_hmac** (`object`) **(required)** - Esp Hmac (String, String)
  - **mode_tunnel** (`boolean`) - Mode Tunnel (Boolean)
- **ikev2** (`object`) - Ikev2 (Object)

Elements:
- nat_keepalive
- dpd_interval
- dpd_query
- dpd_retry
- http_url_certificate_lookup
- profile...
  - **nat_keepalive** (`object`) - Nat Keepalive (Integer, String)
  - **dpd_interval** (`object`) - Dpd Interval (Integer, String)
  - **dpd_query** (`object`) - Dpd Query (String, String)
  - **dpd_retry** (`object`) - Dpd Retry (Integer, String)
  - **http_url_certificate_lookup** (`boolean`) - Http Url Certificate Lookup (Boolean)
  - **profiles** (`array`) - Profiles (List - Object)

Elements:
- name (required)
- authentication_local_pre_share
- authentication_remote_pre_share...
    - **name** (`string`) **(required)** - Name (String)
    - **authentication_local_pre_share** (`boolean`) - Authentication Local Pre Share (Boolean)
    - **authentication_remote_pre_share** (`boolean`) - Authentication Remote Pre Share (Boolean)
    - **config_exchange_request** (`boolean`) - Config Exchange Request (Boolean)
    - **description** (`string`) - Description (String)
    - **dpd_interval** (`object`) - Dpd Interval (Integer, String)
    - **dpd_query** (`object`) - Dpd Query (String, String)
    - **dpd_retry** (`object`) - Dpd Retry (Integer, String)
    - **identity_local_address** (`object`) - Identity Local Address (String, String)
    - **identity_local_key_id** (`string`) - IDentity Local Key ID (String)
    - **ivrf** (`string`) - Ivrf (String)
    - **keyring_local** (`string`) - Keyring Local (String)
    - **lifetime** (`object`) - Lifetime (Integer, String)
    - **match_address_local_interface_loopback** (`array`) - Match Address Local Interface Loopback (List - Object)

Elements:
- loopback_number (required)
      - **loopback_number** (`object`) **(required)** - Loopback Number (Integer, String)
    - **match_address_local_interface_loopback_legacy** (`object`) - Match Address Local Interface Loopback Legacy (Integer, String)
    - **match_address_local_ip** (`object`) - Match Address Local IP (String, String)
    - **match_fvrf** (`string`) - Match Fvrf (String)
    - **match_fvrf_any** (`boolean`) - Match Fvrf Any (Boolean)
    - **match_identity_remote_ipv4_addresses** (`array`) - Match Identity Remote Ipv4 Addresses (List - Object)

Elements:
- address (required)
- mask
      - **address** (`object`) **(required)** - Address (String, String)
      - **mask** (`object`) - Mask (String, String)
    - **match_identity_remote_ipv6_prefixes** (`array`) - Match Identity Remote IPv6 Prefixes (List - String)
    - **match_identity_remote_keys** (`array`) - Match Identity Remote Keys (List - String)
    - **match_inbound_only** (`boolean`) - Match Inbound Only (Boolean)
  - **keyrings** (`array`) - Keyrings (List - Object)

Elements:
- name (required)
- peers
    - **name** (`string`) **(required)** - Name (String)
    - **peers** (`array`) - Peers (List - Object)

Elements:
- name (required)
- description
- hostname
- identity_address
- identity_email_domain
-...
      - **name** (`string`) **(required)** - Name (String)
      - **description** (`string`) - Description (String)
      - **hostname** (`string`) - Hostname (String)
      - **identity_address** (`object`) - Identity Address (String, String)
      - **identity_email_domain** (`string`) - Identity Email Domain (String)
      - **identity_email_name** (`string`) - Identity Email Name (String)
      - **identity_fqdn_domain** (`string`) - Identity FQDN Domain (String)
      - **identity_fqdn_name** (`string`) - Identity FQDN Name (String)
      - **identity_key_id** (`string`) - IDentity Key ID (String)
      - **ipv4_address** (`object`) - Ipv4 Address (String, String)
      - **ipv4_mask** (`object`) - Ipv4 Mask (String, String)
      - **ipv6_prefix** (`string`) - IPv6 Prefix (String)
      - **pre_shared_key** (`string`) - Pre Shared Key (String)
      - **pre_shared_key_encryption** (`object`) - Pre Shared Key Encryption (String, String)
      - **pre_shared_key_local** (`string`) - Pre Shared Key Local (String)
      - **pre_shared_key_local_encryption** (`object`) - Pre Shared Key Local Encryption (String, String)
      - **pre_shared_key_remote** (`string`) - Pre Shared Key Remote (String)
      - **pre_shared_key_remote_encryption** (`object`) - Pre Shared Key Remote Encryption (String, String)
  - **policies** (`array`) - Policies (List - Object)

Elements:
- name (required)
- proposals (required)
- device
- match_address_local_ip
- match_f...
    - **name** (`string`) **(required)** - Name (String)
    - **proposals** (`array`) **(required)** - Proposals (List - String)
    - **device** (`string`) - Device (String)
    - **match_address_local_ip** (`array`) - Match Address Local IP (List - String)
    - **match_fvrf** (`string`) - Match Fvrf (String)
    - **match_fvrf_any** (`boolean`) - Match Fvrf Any (Boolean)
    - **match_inbound_only** (`boolean`) - Match Inbound Only (Boolean)
  - **proposals** (`array`) - Proposals (List - Object)

Elements:
- name (required)
- encryption
- group
- integrity
- prf
    - **name** (`string`) **(required)** - Name (String)
    - **encryption** (`object`) - Encryption (Array, String)
    - **group** (`object`) - Group (Array, String)
    - **integrity** (`object`) - Integrity (Array, String)
    - **prf** (`object`) - Prf (Array, String)
- **pki** (`object`) - PKI (Object)

Elements:
- trustpoints
  - **trustpoints** (`array`) - Trustpoints (List - Object)

Elements:
- id (required)
- enrollment_mode_ra
- enrollment_pkcs12
- enrollment_selfsigned
...
    - **id** (`string`) **(required)** - ID (String)
    - **enrollment_mode_ra** (`boolean`) - Enrollment Mode RA (Boolean)
    - **enrollment_pkcs12** (`boolean`) - Enrollment Pkcs12 (Boolean)
    - **enrollment_selfsigned** (`boolean`) - Enrollment Selfsigned (Boolean)
    - **enrollment_terminal** (`boolean`) - Enrollment Terminal (Boolean)
    - **hash** (`object`) - Hash (String, String)
    - **revocation_check** (`object`) - Revocation Check (Array, String)
    - **rsakeypair** (`string`) - Rsakeypair (String)
    - **source_interface** (`string`) - Source Interface (String)
    - **subject_name** (`string`) - Subject Name (String)
    - **usage** (`object`) - Usage (String, String)
- **engine** (`object`) - Engine (Object)

Elements:
- compliance_shield_disable
  - **compliance_shield_disable** (`boolean`) - Compliance Shield Disable (Boolean)