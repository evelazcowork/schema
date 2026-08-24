# Network as Code - Local Schema Documentation

_Generated: 2026-08-18 10:55_
_Source: github.com/netascode/schema_

## Platforms

- [IOSXE](iosxe/README.md)
- [NXOS](nxos/README.md)
- [IOSXR](iosxr/README.md)
- [APIC](apic/README.md)
- [NDO](ndo/README.md)
- [VXLAN](vxlan/README.md)
- [SDWAN](sdwan/README.md)
- [MERAKI](meraki/README.md)
- [ISE](ise/README.md)
- [FMC](fmc/README.md)
- [CATALYST_CENTER](catalyst_center/README.md)
- [HYPERFABRIC](hyperfabric/README.md)
- [EXISTING](existing/README.md)

## Usage

To update after schema changes:
```bash
cd nac_schema
git pull
python generate_docs.py
```

To check for schema updates:
```bash
python check_updates.py
```