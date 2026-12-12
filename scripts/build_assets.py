"""Rebuild the local game models from version-controlled sources."""
import argparse
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile

ASSETS = Path(__file__).resolve().parents[1] / "assets"
KNIGHT = ASSETS / "characters" / "lantern_knight"
OUTPUT = ASSETS / "gltf"

# The saved scene mutes Run so the viewport previews Idle. Export both tracks.
EXPORT = """
import bpy, sys
for obj in bpy.context.scene.objects:
    if obj.type == "ARMATURE" and obj.animation_data:
        for track in obj.animation_data.nla_tracks:
            track.mute = False
bpy.ops.export_scene.gltf(filepath=sys.argv[-1], export_format="GLB",
                          export_animation_mode="NLA_TRACKS", export_force_sampling=True)
"""


def validate(path, clips):
    with path.open("rb") as f:
        magic, version, size, length, kind = struct.unpack("<4sIII4s", f.read(20))
        if (magic, version, size, kind) != (b"glTF", 2, path.stat().st_size, b"JSON"):
            raise ValueError(f"Invalid GLB header in {path.name}")
        model = json.loads(f.read(length))
    names = {a["name"] for a in model.get("animations", []) if a.get("channels")}
    if not model.get("meshes") or not model.get("skins") or not clips <= names:
        raise ValueError(f"{path.name} needs a skinned mesh and clips {sorted(clips)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", choices=["sculta", "blender"], help="Build one variant")
    args = parser.parse_args()
    jobs = []
    if args.only != "blender":
        for tool in ("sculta", "bonedry"):
            if not shutil.which(tool):
                parser.error(f"Missing {tool} on PATH. See README.md for setup.")
        jobs.append(("lantern_knight.glb", {"Idle-loop"},
                     [sys.executable, KNIGHT / "sculta" / "knight.py", "--glb-only"]))
    if args.only != "sculta":
        blender = shutil.which(os.environ.get("BLENDER", "blender"))
        if not blender and sys.platform == "darwin":
            blender = shutil.which("/Applications/Blender.app/Contents/MacOS/Blender")
        if not blender:
            parser.error("Set BLENDER to the Blender executable, or use --only sculta.")
        jobs.append(("lantern_knight_blender.glb", {"Idle_loop", "Run_loop"},
                     [blender, "--background", "--factory-startup", "--disable-autoexec",
                      KNIGHT / "lantern_knight.blend", "--python-exit-code", "1",
                      "--python-expr", EXPORT, "--"]))

    # Publish only after every requested export passes validation.
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=OUTPUT) as tmp:
        for name, clips, command in jobs:
            path = Path(tmp) / name
            print(f"Building {name}", flush=True)
            subprocess.run([*command, path], check=True, stdout=subprocess.DEVNULL)
            validate(path, clips)
        for name, _, _ in jobs:
            (Path(tmp) / name).replace(OUTPUT / name)
            print(f"Built {OUTPUT / name}")


if __name__ == "__main__":
    main()
