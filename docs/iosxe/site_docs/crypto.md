<!-- Source: https://netascode.cisco.com/docs/data_models/iosxe/device/crypto/ -->
<!-- Fetched: 2026-08-18 -->

# IOS-XE Crypto Configuration Data Model

## Overview

The Crypto module provides cryptographic services for secure communications, including Public Key Infrastructure (PKI), IPsec VPN tunnels, and IKEv2 protocols. It manages certificates, encryption policies, and security associations for site-to-site and remote access VPN scenarios.

## Configuration Structure

### Root: `crypto`

Located at: `iosxe.devices.configuration.crypto`

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `ipsec_profiles` | List | No | IPsec profile configurations |
| `ipsec_transform_sets` | List | No | Transform set definitions |
| `ikev2` | Object | No | IKEv2 protocol settings |
| `pki` | Object | No | Public Key Infrastructure |

---

## IPsec Transform Sets

### `ipsec_transform_sets[]`

| Attribute | Type | Required | Values/Range | Notes |
|-----------|------|----------|--------------|-------|
| `name` | String | Yes | — | Unique identifier |
| `esp` | Choice | Yes | `esp-3des`, `esp-aes`, `esp-des`, `esp-gcm`, `esp-gmac`, `esp-null`, `esp-seal` | Encapsulating Security Payload |
| `esp_hmac` | Choice | Yes | `esp-md5-hmac`, `esp-sha-hmac`, `esp-sha256-hmac`, `esp-sha384-hmac`, `esp-sha512-hmac` | HMAC algorithm |
| `mode_tunnel` | Boolean | No | `true`, `false` | Tunnel mode operation |
| `set_transform_set` | List[String] | No | — | Associated transform sets |
| `set_ikev2_profile` | String | No | — | IKEv2 profile reference |
| `set_isakmp_profile` | String | No | — | ISAKMP profile reference |

---

## IPsec Profiles

### `ipsec_profiles[]`

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `name` | String | Yes | Profile identifier |
| `set_transform_set` | List[String] | No | Associated transform sets |
| `set_ikev2_profile` | String | No | IKEv2 profile reference |
| `set_isakmp_profile` | String | No | ISAKMP profile reference |

---

## IKEv2 Configuration

### `ikev2`

| Attribute | Type | Required | Range/Values | Default |
|-----------|------|----------|--------------|---------|
| `nat_keepalive` | Integer | No | 5–3600 (seconds) | — |
| `dpd_interval` | Integer | No | 10–3600 (seconds) | — |
| `dpd_query` | Choice | No | `on-demand`, `periodic` | — |
| `dpd_retry` | Integer | No | 2–60 | — |
| `http_url_certificate_lookup` | Boolean | No | `true`, `false` | — |
| `profiles` | List | No | — | — |
| `keyrings` | List | No | — | — |
| `policies` | List | No | — | — |
| `proposals` | List | No | — | — |

### `ikev2.profiles[]`

| Attribute | Type | Required | Range/Values | Notes |
|-----------|------|----------|--------------|-------|
| `name` | String | Yes | — | Profile identifier |
| `description` | String | No | — | Text description |
| `authentication_local_pre_share` | Boolean | No | `true`, `false` | Local pre-shared key auth |
| `authentication_remote_pre_share` | Boolean | No | `true`, `false` | Remote pre-shared key auth |
| `config_exchange_request` | Boolean | No | `true`, `false` | Request config exchange |
| `dpd_interval` | Integer | No | 10–3600 | Dead peer detection interval |
| `dpd_query` | Choice | No | `on-demand`, `periodic` | DPD query mode |
| `dpd_retry` | Integer | No | 2–60 | DPD retry count |
| `identity_local_address` | String | No | — | Local identity address |
| `identity_local_key_id` | String | No | — | Local key identifier |
| `ivrf` | String | No | — | Internal VRF |
| `keyring_local` | String | No | — | Local keyring reference |
| `match_address_local_ip` | String | No | — | IP address matching |
| `match_fvrf` | String | No | — | Front-side VRF |
| `match_fvrf_any` | Boolean | No | `true`, `false` | Match any front-side VRF |
| `match_identity_remote_ipv4_addresses` | List | No | — | Remote IPv4 identities |
| `match_identity_remote_ipv6_prefixes` | List[String] | No | — | Remote IPv6 prefixes |
| `match_identity_remote_keys` | List[String] | No | — | Remote key identifiers |
| `match_inbound_only` | Boolean | No | `true`, `false` | Inbound processing only |

### `ikev2.profiles[].match_identity_remote_ipv4_addresses[]`

| Attribute | Type | Required |
|-----------|------|----------|
| `address` | String | Yes |
| `mask` | String | No |

### `ikev2.keyrings[]`

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `name` | String | Yes | Keyring identifier |
| `peers` | List | No | Associated peers |

### `ikev2.keyrings[].peers[]`

| Attribute | Type | Required | Values/Range | Notes |
|-----------|------|----------|--------------|-------|
| `name` | String | Yes | — | Peer identifier |
| `description` | String | No | — | Text description |
| `hostname` | String | No | — | Peer hostname |
| `identity_address` | String | No | — | Identity address |
| `identity_email_domain` | String | No | — | Email domain identity |
| `identity_email_name` | String | No | — | Email name identity |
| `identity_fqdn_domain` | String | No | — | FQDN domain identity |
| `identity_fqdn_name` | String | No | — | FQDN name identity |
| `identity_key_id` | String | No | — | Key identifier |
| `ipv4_address` | String | No | — | IPv4 address |
| `ipv4_mask` | String | No | — | IPv4 netmask |
| `ipv6_prefix` | String | No | — | IPv6 prefix |
| `pre_shared_key` | String | No | — | Shared secret |
| `pre_shared_key_encryption` | Choice | No | `0`, `6` | Encryption type (0=clear, 6=encrypted) |
| `pre_shared_key_local` | String | No | — | Local pre-shared key |
| `pre_shared_key_local_encryption` | Choice | No | `0`, `6` | Local encryption type |
| `pre_shared_key_remote` | String | No | — | Remote pre-shared key |
| `pre_shared_key_remote_encryption` | Choice | No | `0`, `6` | Remote encryption type |

### `ikev2.policies[]`

| Attribute | Type | Required | Notes |
|-----------|------|----------|-------|
| `name` | String | Yes | Policy identifier |
| `proposals` | List[String] | Yes | Associated proposal names |
| `device` | String | No | Device reference |
| `match_address_local_ip` | List[String] | No | Local IP addresses |
| `match_fvrf` | String | No | Front-side VRF |
| `match_fvrf_any` | Boolean | No | Match any front-side VRF |
| `match_inbound_only` | Boolean | No | Inbound processing only |

### `ikev2.proposals[]`

| Attribute | Type | Required | Values | Notes |
|-----------|------|----------|--------|-------|
| `name` | String | Yes | — | Proposal identifier |
| `encryption` | List[Choice] | No | `aes_cbc_128`, `aes_cbc_192`, `aes_cbc_256`, `aes_gcm_128`, `aes_gcm_256`, `en_3des` | Encryption algorithms |
| `group` | List[Choice] | No | `1`, `2`, `14`, `15`, `16`, `19`, `20`, `21`, `24` | DH groups |
| `integrity` | List[Choice] | No | `md5`, `sha1`, `sha256`, `sha384`, `sha512` | Integrity algorithms |
| `prf` | List[Choice] | No | `md5`, `sha1`, `sha256`, `sha384`, `sha512` | Pseudo-random function |

---

## PKI Configuration

### `pki`

| Attribute | Type | Required |
|-----------|------|----------|
| `trustpoints` | List | No |

### `pki.trustpoints[]`

| Attribute | Type | Required | Values/Range | Notes |
|-----------|------|----------|--------------|-------|
| `id` | String | Yes | — | Trustpoint identifier |
| `enrollment_mode_ra` | Boolean | No | `true`, `false` | RA enrollment mode |
| `enrollment_pkcs12` | Boolean | No | `true`, `false` | PKCS#12 enrollment |
| `enrollment_selfsigned` | Boolean | No | `true`, `false` | Self-signed certificate |
| `enrollment_terminal` | Boolean | No | `true`, `false` | Terminal enrollment |
| `hash` | Choice | No | `md5`, `sha1`, `sha256`, `sha384`, `sha512` | Hash algorithm |
| `revocation_check` | List[String] | No | — | Revocation checking methods |
| `rsakeypair` | String | No | — | RSA keypair name |
| `source_interface` | String | No | — | Source interface |
| `subject_name` | String | No | — | Certificate subject name |
| `usage` | Choice | No | `ike`, `ssl-client`, `ssl-server` | Certificate usage |

---

## Key Notes

- **DPD (Dead Peer Detection)**: Configured at both global and profile levels; profile settings override global
- **Pre-shared Keys**: Support both clear text (type `0`) and encrypted (type `6`) formats
- **Transform Sets**: Require both ESP encryption and HMAC authentication algorithms
- **Identity Matching**: Profiles support multiple remote identity formats (IPv4, IPv6, FQDN, email, key ID)
