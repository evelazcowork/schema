# NDO: remote_locations

Remote Locations (List - Object)

Elements:
- name (required)
- description
- hostname_ip (required)
- port
- protocol
- path
- authentication
- username
- password
- ssh_key
- passphrase

## Attributes

- **name** (`string`) **(required)** - Name (String)
- **description** (`string`) - Description (String)
- **hostname_ip** (`string`) **(required)** - Hostname IP (String)
- **port** (`integer`) - Port (Integer)
- Default value: 22
- Maximum value: 65535
  - Default: `22` | Range: .. - 65535
- **protocol** (`string`) - Protocol (String)
- Default value: sftp
- Allowed values: scp, sftp
  - Allowed: `scp`, `sftp` | Default: `sftp`
- **path** (`string`) - Path (String)
- Default value: /
  - Default: `/`
- **authentication** (`string`) - Authentication (String)
- Default value: password
- Allowed values: password, sshKey
  - Allowed: `password`, `sshKey` | Default: `password`
- **username** (`string`) - Username (String)
- **password** (`object`) - Password (String, Null)
- **ssh_key** (`object`) - SSH Key (String, Null)
- **passphrase** (`object`) - Passphrase (String, Null)