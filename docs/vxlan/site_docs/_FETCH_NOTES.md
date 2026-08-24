# VXLAN Site Docs Fetch Notes

_Date: 2026-08-18_

## Successfully Fetched
- overview.md - VXLAN overview and section structure
- features.md - Feature index/catalog
- fabric.md - Fabric name/type configuration with examples
- multisite.md - Multisite/MSD configuration with defaults

## 404 / Not Fetchable (JavaScript-rendered pages)
The following pages returned 404 when accessed via static URL fetch. These are likely
client-side rendered (SPA) pages that require JavaScript execution. The attribute details
for these are available in the schema-generated docs (`../sections/` or `../device/`).

- /docs/data_models/vxlan/global/dns/
- /docs/data_models/vxlan/global/route_map/
- /docs/data_models/vxlan/global/route_tag/
- /docs/data_models/vxlan/topology/leaf/
- /docs/data_models/vxlan/topology/spine/
- /docs/data_models/vxlan/topology/border_gateway/
- /docs/data_models/vxlan/topology/border_gateway_spine/
- /docs/data_models/vxlan/underlay/general/
- /docs/data_models/vxlan/underlay/interfaces/
- /docs/data_models/vxlan/underlay/vpc/
- /docs/data_models/vxlan/overlay/networks/
- /docs/data_models/vxlan/overlay/vrfs/
- /docs/data_models/vxlan/overlay_extensions/interfaces/
- /docs/data_models/vxlan/policy/policy/

## Workaround
All attribute details are available in:
1. The schema-generated markdown docs (from schema.json)
2. The raw JSON schema at `../../models/vxlan.json`
