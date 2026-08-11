"""Build and smoke-test the Kaggriculture submission archive."""

from pathlib import Path
import hashlib
import tarfile

ROOT = Path(__file__).resolve().parent
MAIN = ROOT / "main.py"
ARCHIVE = ROOT / "submission.tar.gz"

agent_source = MAIN.read_bytes()
compile(agent_source, str(MAIN), "exec")

with tarfile.open(ARCHIVE, "w:gz") as archive:
    archive.add(MAIN, arcname="main.py")

namespace = {}
exec(compile(agent_source, str(MAIN), "exec"), namespace)

smoke_obs = {
    "player": 0,
    "step": 0,
    "day": 0,
    "farms": [
        {"farmer": [0, 0], "hands": [], "tiles": [], "money": 3000},
        {"farmer": [0, 0], "hands": [], "tiles": [], "money": 3000},
    ],
    "private": {"shed": {}, "seeds": {}, "inventories": []},
    "market": {"inventory": {}, "prices": {}},
    "town": {"unlocked_shops": []},
}

action = namespace["agent"](
    smoke_obs,
    {"townCenterSellInterval": 24, "turnsPerDay": 24},
)
assert set(action) == {"farmer", "hands", "market"}

print(
    {
        "main.py bytes": len(agent_source),
        "sha256": hashlib.sha256(agent_source).hexdigest(),
        "compile": "ok",
        "schema smoke": "ok",
        "archive": ARCHIVE.name,
    }
)
