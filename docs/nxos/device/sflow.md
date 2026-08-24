# NXOS: sflow

Sflow (Object)

Elements:
- agent_ip
- collector_port
- collectors
- counter_poll_interval
- extended_bgp
- extended_switch
- max_datagram_size
- max_sampled_size
- sampling_rate

## Attributes

- **agent_ip** (`string`) - Agent IP (String)
- **collector_port** (`object`) - Collector Port (Integer, String)
- **collectors** (`array`) - Collectors (List - Object)

Elements:
- address (required)
- vrf
- source_address
  - **address** (`string`) **(required)** - Address (String)
  - **vrf** (`string`) - VRF (String)
  - **source_address** (`string`) - Source Address (String)
- **counter_poll_interval** (`object`) - Counter Poll Interval (Integer, String)
- **extended_bgp** (`boolean`) - Extended BGP (Boolean)
- **extended_switch** (`boolean`) - Extended Switch (Boolean)
- **max_datagram_size** (`object`) - Max Datagram Size (Integer, String)
- **max_sampled_size** (`object`) - Max Sampled Size (Integer, String)
- **sampling_rate** (`object`) - Sampling Rate (Integer, String)