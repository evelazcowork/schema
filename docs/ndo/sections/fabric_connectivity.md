# NDO: fabric_connectivity

Fabric Connectivity (Object)

Elements:
- bgp

## Attributes

- **bgp** (`object`) - BGP (Object)

Elements:
- peering_type
- ttl
- max_as
- keepalive_interval
- hold_interval
- stale_interval
- graceful_r...
  - **peering_type** (`string`) - Peering Type (String)
- Default value: full-mesh
- Allowed values: full-mesh, route-reflector
    - Allowed: `full-mesh`, `route-reflector` | Default: `full-mesh`
  - **ttl** (`integer`) - TTL (Integer)
- Default value: 16
- Minimum value: 1
- Maximum value: 255
    - Default: `16` | Range: 1 - 255
  - **max_as** (`integer`) - Max AS (Integer)
- Maximum value: 2000
    - Range: .. - 2000
  - **keepalive_interval** (`integer`) - Keepalive Interval (Integer)
- Default value: 60
- Maximum value: 3600
    - Default: `60` | Range: .. - 3600
  - **hold_interval** (`integer`) - Hold Interval (Integer)
- Default value: 180
- Maximum value: 3600
    - Default: `180` | Range: .. - 3600
  - **stale_interval** (`integer`) - Stale Interval (Integer)
- Default value: 300
- Minimum value: 1
- Maximum value: 3600
    - Default: `300` | Range: 1 - 3600
  - **graceful_restart** (`boolean`) - Graceful Restart (Boolean)
- Default value: true
    - Default: `true`