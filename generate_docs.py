"""
Generate human-readable markdown documentation from the NaC schema.json.
Run: python generate_docs.py
Re-run after 'git pull' to regenerate from updated schemas.
"""

import json
import os
import sys
from datetime import datetime


SCHEMA_FILE = os.path.join(os.path.dirname(__file__), "schema.json")
DOCS_DIR = os.path.join(os.path.dirname(__file__), "docs")
MODELS_DIR = os.path.join(os.path.dirname(__file__), "models")

PLATFORMS = [
    "iosxe", "nxos", "iosxr", "apic", "ndo", "vxlan",
    "sdwan", "meraki", "ise", "fmc", "catalyst_center",
    "hyperfabric", "existing"
]


def extract_attributes(schema_obj, depth=0, max_depth=6):
    """Recursively extract all attributes with their properties."""
    lines = []
    indent = "  " * depth

    if not isinstance(schema_obj, dict):
        return lines

    if "properties" in schema_obj:
        required_list = schema_obj.get("required", [])
        for key, val in schema_obj["properties"].items():
            typ = val.get("type", "")
            desc = val.get("description", "").strip()
            # Clean up description - take first sentence or first 120 chars
            if desc and len(desc) > 120:
                first_period = desc.find(".")
                if first_period > 0 and first_period < 150:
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

            # Recurse
            if typ == "object" and depth < max_depth:
                lines.extend(extract_attributes(val, depth + 1, max_depth))
            elif typ == "array" and "items" in val and depth < max_depth:
                items = val["items"]
                if isinstance(items, dict) and (
                    items.get("type") == "object" or "properties" in items
                ):
                    lines.extend(extract_attributes(items, depth + 1, max_depth))

    return lines


def generate_platform_docs(platform_name, platform_schema, docs_dir):
    """Generate documentation for a single platform."""
    platform_dir = os.path.join(docs_dir, platform_name)
    os.makedirs(platform_dir, exist_ok=True)

    # Generate overview
    overview_lines = [
        f"# {platform_name.upper()} Data Model",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_",
        "",
    ]

    if not isinstance(platform_schema, dict):
        overview_lines.append("Schema is not an object - skipping.")
        with open(os.path.join(platform_dir, "README.md"), "w") as f:
            f.write("\n".join(overview_lines))
        return 0

    # Walk the structure to find feature groupings
    desc = platform_schema.get("description", "")
    if desc:
        overview_lines.append(f"{desc}")
        overview_lines.append("")

    file_count = 0

    # Try to find configuration features at various depths
    # Common patterns: properties.global.properties.configuration.properties.*
    #                  properties.devices[].properties.*
    #                  properties.* (flat)

    def find_features(obj, path_parts=None):
        """Find the feature-level properties to document."""
        if path_parts is None:
            path_parts = []
        features = {}

        if not isinstance(obj, dict):
            return features

        props = obj.get("properties", {})
        for key, val in props.items():
            current_path = path_parts + [key]
            if not isinstance(val, dict):
                continue

            # If this has its own properties with multiple children, it's a feature
            child_props = val.get("properties", {})
            if len(child_props) > 2:
                # Could be a grouping level or a leaf feature
                # Check if children themselves have many properties (grouping)
                # vs having simple scalar fields (leaf feature)
                has_complex_children = sum(
                    1
                    for c in child_props.values()
                    if isinstance(c, dict)
                    and len(c.get("properties", {})) > 2
                )
                if has_complex_children > 3:
                    # This is a grouping level, recurse
                    sub = find_features(val, current_path)
                    features.update(sub)
                else:
                    # This is a feature
                    features["/".join(current_path)] = val
            elif val.get("type") == "array" and "items" in val:
                items = val["items"]
                if isinstance(items, dict) and len(items.get("properties", {})) > 1:
                    features["/".join(current_path)] = val

        return features

    # Strategy 1: global.configuration.* (iosxe, nxos pattern)
    plat_props = platform_schema.get("properties", {})
    global_obj = plat_props.get("global", {}) if "properties" in platform_schema else {}
    if isinstance(global_obj, dict):
        config_obj = global_obj.get("properties", {}).get("configuration", {})
        if config_obj and "properties" in config_obj:
            config_features = config_obj["properties"]
            subdir = os.path.join(platform_dir, "device")
            os.makedirs(subdir, exist_ok=True)
            overview_lines.append("## Device Configuration Features")
            overview_lines.append("")
            for feat_name in sorted(config_features.keys()):
                feat_schema = config_features[feat_name]
                overview_lines.append(f"- [{feat_name}](device/{feat_name}.md)")
                feat_lines = [
                    f"# {platform_name.upper()}: {feat_name}",
                    "",
                ]
                feat_desc = ""
                if isinstance(feat_schema, dict):
                    feat_desc = feat_schema.get("description", "")
                if feat_desc:
                    feat_lines.append(feat_desc)
                    feat_lines.append("")
                feat_lines.append("## Attributes")
                feat_lines.append("")
                if isinstance(feat_schema, dict):
                    feat_lines.extend(extract_attributes(feat_schema))
                filepath = os.path.join(subdir, f"{feat_name}.md")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write("\n".join(feat_lines))
                file_count += 1
            overview_lines.append("")

    # Strategy 2: devices[].properties (entity level)
    plat_props = platform_schema.get("properties", {})
    for entity_key in ["devices", "device_groups", "interface_groups", "templates"]:
        entity_schema = plat_props.get(entity_key)
        if entity_schema and isinstance(entity_schema, dict):
            subdir = os.path.join(platform_dir, "entity")
            os.makedirs(subdir, exist_ok=True)
            feat_lines = [
                f"# {platform_name.upper()}: {entity_key}",
                "",
            ]
            ent_desc = entity_schema.get("description", "")
            if ent_desc:
                feat_lines.append(ent_desc)
                feat_lines.append("")
            feat_lines.append("## Attributes")
            feat_lines.append("")
            if entity_schema.get("type") == "array" and "items" in entity_schema:
                feat_lines.extend(extract_attributes(entity_schema["items"]))
            else:
                feat_lines.extend(extract_attributes(entity_schema))
            filepath = os.path.join(subdir, f"{entity_key}.md")
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("\n".join(feat_lines))
            file_count += 1
            overview_lines.append(f"- [{entity_key}](entity/{entity_key}.md)")

    # Strategy 3: Flat top-level features (apic, meraki, ise, etc.)
    has_config = (
        isinstance(global_obj, dict)
        and "properties" in global_obj.get("properties", {}).get("configuration", {})
    )
    if not has_config:
        documented_keys = {"devices", "device_groups", "interface_groups", "templates", "global"}
        remaining = {k: v for k, v in plat_props.items() if k not in documented_keys}
        if remaining:
            overview_lines.append("")
            overview_lines.append("## Sections")
            overview_lines.append("")
            subdir = os.path.join(platform_dir, "sections")
            os.makedirs(subdir, exist_ok=True)
            for sect_name in sorted(remaining.keys()):
                sect_schema = remaining[sect_name]
                if not isinstance(sect_schema, dict):
                    continue
                overview_lines.append(f"- [{sect_name}](sections/{sect_name}.md)")
                feat_lines = [
                    f"# {platform_name.upper()}: {sect_name}",
                    "",
                ]
                sect_desc = sect_schema.get("description", "")
                if sect_desc:
                    feat_lines.append(sect_desc)
                    feat_lines.append("")
                feat_lines.append("## Attributes")
                feat_lines.append("")
                if sect_schema.get("type") == "array" and "items" in sect_schema:
                    feat_lines.extend(extract_attributes(sect_schema["items"]))
                else:
                    feat_lines.extend(extract_attributes(sect_schema))
                filepath = os.path.join(subdir, f"{sect_name}.md")
                with open(filepath, "w", encoding="utf-8") as f:
                    f.write("\n".join(feat_lines))
                file_count += 1

    # Write overview
    with open(os.path.join(platform_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(overview_lines))
    file_count += 1

    return file_count


def main():
    print(f"Loading schema from: {SCHEMA_FILE}")
    with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
        schema = json.load(f)

    os.makedirs(DOCS_DIR, exist_ok=True)
    os.makedirs(MODELS_DIR, exist_ok=True)

    props = schema.get("properties", {})
    total_files = 0

    # Split and generate docs for each platform
    for platform in PLATFORMS:
        if platform not in props:
            print(f"  SKIP {platform} (not in schema)")
            continue
        platform_schema = props[platform]

        # Save individual model JSON
        model_path = os.path.join(MODELS_DIR, f"{platform}.json")
        with open(model_path, "w", encoding="utf-8") as f:
            json.dump(platform_schema, f, indent=2)
        size_kb = os.path.getsize(model_path) / 1024

        # Generate docs
        count = generate_platform_docs(platform, platform_schema, DOCS_DIR)
        total_files += count
        print(f"  {platform}: {count} doc files ({size_kb:.0f} KB schema)")

    # Also save defaults and modules if present
    for extra in ["defaults", "modules"]:
        if extra in props:
            model_path = os.path.join(MODELS_DIR, f"{extra}.json")
            with open(model_path, "w", encoding="utf-8") as f:
                json.dump(props[extra], f, indent=2)

    # Generate top-level index
    index_lines = [
        "# Network as Code - Local Schema Documentation",
        "",
        f"_Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}_",
        f"_Source: github.com/netascode/schema_",
        "",
        "## Platforms",
        "",
    ]
    for platform in PLATFORMS:
        if platform in props:
            index_lines.append(f"- [{platform.upper()}]({platform}/README.md)")
    index_lines.append("")
    index_lines.append("## Usage")
    index_lines.append("")
    index_lines.append("To update after schema changes:")
    index_lines.append("```bash")
    index_lines.append("cd nac_schema")
    index_lines.append("git pull")
    index_lines.append("python generate_docs.py")
    index_lines.append("```")
    index_lines.append("")
    index_lines.append("To check for schema updates:")
    index_lines.append("```bash")
    index_lines.append("python check_updates.py")
    index_lines.append("```")

    with open(os.path.join(DOCS_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(index_lines))

    print(f"\nDone! Generated {total_files} documentation files in {DOCS_DIR}")


if __name__ == "__main__":
    main()
