"""Verify 45-50 systems config + manifest generation."""
import sys
import importlib
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))

from gui.systems_config import SYSTEMS

# Load manifest_generator via full 10_HUB package import
mg_mod = importlib.import_module('10_HUB.contracts.manifest_generator')
mg = mg_mod.ManifestGenerator()

codes_4550 = ["SPO", "PMS", "AIMS", "SRP", "IDCS", "DCS"]
print("=== Verify 45-50 ===")
for code in codes_4550:
    sys_data = [s for s in SYSTEMS if s["code"] == code][0]
    manifest = mg.from_system_data(sys_data)
    print(f"{code}: group={sys_data['group']} perms={manifest['permissions']}")

print(f"\nTotal systems in config: {len(SYSTEMS)}")
print("ALL_4550_OK")


import ast
ast.parse(open(BASE / "gui" / "systems_config.py", encoding="utf-8-sig").read())
ast.parse(open(BASE / "10_HUB" / "contracts" / "manifest_generator.py", encoding="utf-8-sig").read())
print("SYNTAX_OK")
