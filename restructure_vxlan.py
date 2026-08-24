"""Restructure VXLAN docs to mirror netascode.cisco.com site hierarchy."""

import json
import os
import shutil
from datetime import datetime


def extract_attributes(schema_obj, depth=0, max_depth=6):
    lines = []
    indent = "  " * depth
    if not isinstance(schema_obj, dict):
        return lines
    if "properties" in schema_obj:
        required_list = schema_obj.get("required", [])
        for key, val in schema_obj["properties"].items():
            typ = val.get("type", "")
            desc = val.get("description", "").strip()
            if desc and len(desc) > 120:
                first_period = desc.find(".")
                if 0 < first_period < 150:
                    desc = desc[: first_period + 1]
                else:
                    desc = desc[:120] + "..."
            required = key in required_list
            enum_vals = val.get("enum", [])
            default = val.get("default", None)
            minimum = val.get("minimum", None)
            maximum = val.get("maximum", None)
            min_len = val.get("minLength", None)
            max_len = val.get("maxLength", None)
            pattern = val.get("pattern", None)
            type_str = typ if typ else "object"
            req_mark = " **(required)**" if required else ""
            line = f"{indent}- **{key}** (`{type_str}`){req_mark}"
            if desc:
                line += f" - {desc}"
            lines.append(line)
            constraints = []
            if enum_vals:
                enum_display = [str(e) for e in enum_vals[:15]]
                if len(enum_vals) > 15:
                    enum_display.append(f"... +{len(enum_vals) - 15} more")
                constraints.append("Allowed: `" + "`, `".join(enum_display) + "`")
            if default is not None:
                constraints.append(f"Default: `{default}`")
            if minimum is not None or maximum is not None:
                lo = str(minimum) if minimum is not None else ".."
                hi = str(maximum) if maximum is not None else ".."
                constraints.append(f"Range: {lo} - {hi}")
            if min_len is not None or max_len is not None:
                lo = str(min_len) if min_len is not None else "0"
                hi = str(max_len) if max_len is not None else ".."
                constraints.append(f"Length: {lo} - {hi}")
            if pattern:
                constraints.append(f"Pattern: `{pattern}`")
            if constraints:
                lines.append(f"{indent}  - {' | '.join(constraints)}")
            if typ == "object" and depth < max_depth:
                lines.extend(extract_attributes(val, depth + 1, max_depth))
            elif typ == "array" and "items" in val and depth < max_depth:
                items = val["items"]
                if isinstance(items, dict) and (
                    items.get("type") == "object" or "properties" in items
                ):
                    lines.extend(extract_attributes(items, depth + 1, max_depth))
    return lines


def write_doc(filepath, title, schema_obj, is_array=False):
    lines = [
        f"# {title}",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_",
        "",
    ]
    desc = schema_obj.get("description", "") if isinstance(schema_obj, dict) else ""
    if desc:
        lines.append(desc)
        lines.append("")
    lines.append("## Attributes")
    lines.append("")
    if is_array and "items" in schema_obj:
        lines.extend(extract_attributes(schema_obj["items"]))
    else:
        lines.extend(extract_attributes(schema_obj))

    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)

    with open("models/vxlan.json", "r") as f:
        vxlan = json.load(f)

    props = vxlan["properties"]
    base = "docs/vxlan"

    # Remove old flat sections folder
    if os.path.exists(f"{base}/sections"):
        shutil.rmtree(f"{base}/sections")

    # === FABRIC ===
    write_doc(f"{base}/fabric/fabric.md", "VXLAN: Fabric", props["fabric"])

    # === GLOBAL ===
    global_obj = props["global"]
    for global_type in ["ebgp", "ibgp", "external"]:
        if global_type in global_obj.get("properties", {}):
            write_doc(
                f"{base}/global/{global_type}.md",
                f"VXLAN: Global - {global_type}",
                global_obj["properties"][global_type],
            )

    # === TOPOLOGY ===
    topo = props["topology"]
    topo_props = topo.get("properties", {})

    # switches
    if "switches" in topo_props:
        switches_schema = topo_props["switches"]
        write_doc(
            f"{base}/topology/switches.md",
            "VXLAN: Topology - Switches",
            switches_schema,
            is_array=True,
        )
        # Extract interfaces from within switches
        items = switches_schema.get("items", {})
        if "properties" in items and "interfaces" in items["properties"]:
            intf_schema = items["properties"]["interfaces"]
            write_doc(
                f"{base}/topology/interfaces.md",
                "VXLAN: Topology - Switch Interfaces",
                intf_schema,
                is_array=True,
            )

    # vpc_peers
    if "vpc_peers" in topo_props:
        write_doc(
            f"{base}/topology/vpc_peers.md",
            "VXLAN: Topology - vPC Peers",
            topo_props["vpc_peers"],
            is_array=True,
        )

    # tor_peers
    if "tor_peers" in topo_props:
        write_doc(
            f"{base}/topology/tor_peers.md",
            "VXLAN: Topology - ToR Peers",
            topo_props["tor_peers"],
            is_array=True,
        )

    # fabric_links
    if "fabric_links" in topo_props:
        write_doc(
            f"{base}/topology/fabric_links.md",
            "VXLAN: Topology - Fabric Links",
            topo_props["fabric_links"],
            is_array=True,
        )

    # edge_connections
    if "edge_connections" in topo_props:
        write_doc(
            f"{base}/topology/edge_connections.md",
            "VXLAN: Topology - Edge Connections",
            topo_props["edge_connections"],
            is_array=True,
        )

    # === UNDERLAY ===
    underlay = props["underlay"]
    underlay_props = underlay.get("properties", {})
    for section in ["general", "ipv4", "ipv6", "ospf", "bgp", "isis", "multicast", "bfd"]:
        if section in underlay_props:
            write_doc(
                f"{base}/underlay/{section}.md",
                f"VXLAN: Underlay - {section}",
                underlay_props[section],
            )

    # === OVERLAY ===
    overlay = props["overlay"]
    overlay_props = overlay.get("properties", {})
    for section in ["vrfs", "networks", "vrf_attach_groups", "network_attach_groups"]:
        if section in overlay_props:
            is_arr = overlay_props[section].get("type") == "array"
            write_doc(
                f"{base}/overlay/{section}.md",
                f"VXLAN: Overlay - {section}",
                overlay_props[section],
                is_array=is_arr,
            )

    # === OVERLAY EXTENSIONS ===
    overlay_ext = props["overlay_extensions"]
    overlay_ext_props = overlay_ext.get("properties", {})
    for section in ["vrf_lites", "route_control"]:
        if section in overlay_ext_props:
            is_arr = overlay_ext_props[section].get("type") == "array"
            write_doc(
                f"{base}/overlay_extensions/{section}.md",
                f"VXLAN: Overlay Extensions - {section}",
                overlay_ext_props[section],
                is_array=is_arr,
            )

    # === POLICY ===
    policy = props["policy"]
    policy_props = policy.get("properties", {})
    for section in ["policies", "groups", "switches"]:
        if section in policy_props:
            is_arr = policy_props[section].get("type") == "array"
            write_doc(
                f"{base}/policy/{section}.md",
                f"VXLAN: Policy - {section}",
                policy_props[section],
                is_array=is_arr,
            )

    # === MULTISITE ===
    write_doc(f"{base}/multisite/multisite.md", "VXLAN: Multisite", props["multisite"])
    ms_props = props["multisite"].get("properties", {})
    if "overlay" in ms_props:
        write_doc(
            f"{base}/multisite/overlay.md",
            "VXLAN: Multisite - Overlay",
            ms_props["overlay"],
        )
    if "overlay_dci" in ms_props:
        write_doc(
            f"{base}/multisite/overlay_dci.md",
            "VXLAN: Multisite - Overlay DCI",
            ms_props["overlay_dci"],
        )
    if "isn" in ms_props:
        write_doc(
            f"{base}/multisite/isn.md",
            "VXLAN: Multisite - ISN",
            ms_props["isn"],
        )

    # === README ===
    readme_lines = [
        "# VXLAN Data Model",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_",
        "",
        "## Structure",
        "",
        "```",
        "vxlan/",
        "  fabric/",
        "    fabric.md",
        "  global/",
        "    ebgp.md",
        "    ibgp.md",
        "    external.md",
        "  topology/",
        "    switches.md",
        "    interfaces.md",
        "    vpc_peers.md",
        "    tor_peers.md",
        "    fabric_links.md",
        "    edge_connections.md",
        "  underlay/",
        "    general.md",
        "    ipv4.md",
        "    ipv6.md",
        "    ospf.md",
        "    bgp.md",
        "    isis.md",
        "    multicast.md",
        "    bfd.md",
        "  overlay/",
        "    vrfs.md",
        "    networks.md",
        "    vrf_attach_groups.md",
        "    network_attach_groups.md",
        "  overlay_extensions/",
        "    vrf_lites.md",
        "    route_control.md",
        "  policy/",
        "    policies.md",
        "    groups.md",
        "    switches.md",
        "  multisite/",
        "    multisite.md",
        "    overlay.md",
        "    overlay_dci.md",
        "    isn.md",
        "  site_docs/     (fetched from netascode.cisco.com)",
        "```",
    ]
    with open(f"{base}/README.md", "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines))

    # Count files
    total = 0
    for root, dirs, files in os.walk(base):
        total += len([fi for fi in files if fi.endswith(".md")])

    print(f"VXLAN restructured: {total} docs total")
    print()
    print("Folder structure:")
    for root, dirs, files in sorted(os.walk(base)):
        level = root.replace(base, "").count(os.sep)
        indent = "  " * level
        folder = os.path.basename(root)
        print(f"{indent}{folder}/")
        subindent = "  " * (level + 1)
        for file in sorted(files):
            if file.endswith(".md"):
                print(f"{subindent}{file}")


if __name__ == "__main__":
    main()
