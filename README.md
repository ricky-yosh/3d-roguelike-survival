# 3d-roguelike-survival

> A fast-paced **3D horde survival roguelike** built in **Godot**, focused on procedural generation, modular abilities, and performance-optimized large-scale combat.
> Designed as a **polished portfolio project** that highlights clean architecture, scalable gameplay systems, and real optimization techniques.

---

## 🎮 Game Goals

Step into a procedurally generated arena.
Face overwhelming enemy hordes.
Grow stronger every wave.
See how long you can survive.

This project aims to capture the **satisfying chaos of horde-slayer games** while showcasing the **engineering behind scalable, replayable gameplay**.

---

## 🛣️ Development Roadmap

### Phase 1 — Vertical Slice

* [ ] Player movement and core combat
* [ ] Single enemy with chase + attack AI
* [ ] One **seeded procedural arena**
* [ ] Wave → points → upgrade → next wave loop
* [ ] Basic HUD (HP, points, wave)
* [ ] Death screen and restart

---

### Phase 2 — Abilities & Upgrades

* [ ] Data-driven **ability framework**
* [ ] 3–4 unique abilities (dash, nova, turret, etc.)
* [ ] Upgrade selection UI between waves
* [ ] Stat modifiers (damage, cooldown, AoE, projectiles)
* [ ] Initial balance pass

---

### Phase 3 — Enemies & Wave Director

* [ ] Two new enemy archetypes (ranged, brute)
* [ ] Difficulty scaling via **spawn budgeting**
* [ ] Navigation polish and hit feedback
* [ ] Death VFX and combat readability improvements

---

### Phase 4 — Meta Progression & Persistence

* [ ] Save/load system
* [ ] Between-run meta currency
* [ ] Unlockable upgrades or abilities
* [ ] Run summary with **seed + statistics**

---

### Phase 5 — Performance & Optimization

* [ ] Object pooling (enemies, projectiles, VFX)
* [ ] Reduced-frequency AI updates for distant enemies
* [ ] Enemy caps with stat-based scaling
* [ ] Profiling + written optimization notes
* [ ] Stable framerate during heavy combat

---

### Phase 6 — Polish & Presentation

* [ ] Juice: camera shake, hit flashes, particles, sound
* [ ] Controller support & accessibility options
* [ ] Clean menus and visual cohesion
* [ ] Gameplay GIFs / trailer footage
* [ ] Playable **web or downloadable demo**
* [ ] Final technical documentation

---

## 🛠️ Tech Stack

* **Engine:** Godot (3D)
* **Language:** GDScript
* **Version Control:** Git + GitHub
* **Build Targets:** Desktop + Web

## Rebuild game assets

After cloning, run this from the repository root to generate both Lantern Knight models.

```sh
python3 scripts/build_assets.py
```

The build reads the tracked sources under `assets/characters/` and writes to
`assets/gltf/`, which Git ignores. It checks for meshes, skins and expected
animation clips before replacing the requested exports. Keep edits in the sources.

| Build option | Required tools besides Python 3.10+ | Output |
| --- | --- | --- |
| `--only sculta` | Sculta 0.4.6 and BoneDry 0.2.0 on PATH | `lantern_knight.glb` with idle |
| `--only blender` | Blender 5.2.0 | `lantern_knight_blender.glb` with idle and run |

Omit the option to build both. No pip packages or MCP setup are required.
The script finds Blender on PATH or in the default macOS application directory.
Set `BLENDER` to its executable path for other locations.

To install the tested native CLI revisions with Rust and Git, run these once
and make sure Cargo's bin directory is on PATH.

```sh
cargo install --locked --git https://github.com/wrong-nebula/sculta.git --rev 73d672d120cd83ffb480575c829c17800272af33 --bin sculta sculta-cli
cargo install --locked --git https://github.com/wrong-nebula/bonedry.git --rev be28c17cebe86d4c6d7d508c2ac3c9a39c2efabc --bin bonedry bonedry-cli
```

Previews stay in Git. To refresh the Sculta preview and its GLB, install
Jolteon 0.1.0 and run `python3 assets/characters/lantern_knight/sculta/knight.py`.
When adding new models, register their export command and required clips in
`scripts/build_assets.py`.

---

## 🎯 Portfolio Focus

This project demonstrates the ability to:

* Design **scalable gameplay architectures**
* Implement **AI, procedural generation, and progression systems**
* Build **data-driven, easily extensible mechanics**
* Optimize real-time gameplay with **large enemy counts**
* Deliver a **polished, shippable prototype**

---

## 📸 Media

> Gameplay footage, GIFs, and a playable demo will be added as development progresses.

---

## 📄 License

MIT License.

---

## 👤 Author

Solo-developed as a **gameplay systems and performance engineering portfolio project** using Godot.
