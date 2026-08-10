# ============================================================
# test_contracts_phase6.py - KIỂM TRA PHASE 06 CONTRACT LAYER
# Verify các hợp đồng chuyên biệt hoạt động đúng
# ============================================================

import sys
import io
from pathlib import Path

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))

# Dùng importlib vì 10_HUB bắt đầu bằng chữ số
import importlib
hub = importlib.import_module("10_HUB.contracts")

APIContract = hub.APIContract
APIEndpoint = hub.APIEndpoint
PermissionContract = hub.PermissionContract
STANDARD_ACTIONS = hub.STANDARD_ACTIONS
EventContract = hub.EventContract
HealthContract = hub.HealthContract
LifecycleContract = hub.LifecycleContract
LIFECYCLE_STATES = hub.LIFECYCLE_STATES
LIFECYCLE_ACTIONS = hub.LIFECYCLE_ACTIONS
DependencyContract = hub.DependencyContract
Dependency = hub.Dependency
SystemContract = hub.SystemContract

passed = 0
failed = 0

def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
        print(f"  ✅ {name}")
    else:
        failed += 1
        print(f"  ❌ {name}")

print("=" * 70)
print("KIỂM TRA PHASE 06 — CONTRACT LAYER")
print("=" * 70)

# [1] API Contract
print("\n[1] API CONTRACT")
api = APIContract(base_path="/api/dms", version="v1")
api.add_endpoint("/documents", "GET", "List documents", ["DOC.VIEW"])
api.add_endpoint("/documents", "POST", "Create document", ["DOC.CREATE"])
check("base_path = /api/dms", api.base_path == "/api/dms")
check("2 endpoints", len(api.endpoints) == 2)
ep = api.get_endpoint("/documents", "GET")
check("get_endpoint GET", ep is not None and ep.permissions == ["DOC.VIEW"])
d = api.to_dict()
api2 = APIContract.from_dict(d)
check("to_dict/from_dict roundtrip", api2.summary()["endpoints"] == 2)

# [2] Permission Contract
print("\n[2] PERMISSION CONTRACT")
perm = PermissionContract(system_id="DMS", prefix="DOC", actions=["VIEW", "CREATE"])
perms = perm.generate_permissions()
check("generate DOC.VIEW+DOC.CREATE", perms == ["DOC.VIEW", "DOC.CREATE"])
check("has DOC.VIEW", perm.has("DOC.VIEW"))
check("has DOC.DELETE (false)", not perm.has("DOC.DELETE"))
check("STANDARD_ACTIONS", "VIEW" in STANDARD_ACTIONS and "EXPORT" in STANDARD_ACTIONS)

# [3] Event Contract
print("\n[3] EVENT CONTRACT")
ev = EventContract(system_id="DMS")
ev.add_publish("DOCUMENT_CREATED", "Khi tạo tài liệu", {"doc_id": "string"})
ev.add_publish("DOCUMENT_UPDATED")
ev.add_subscribe("SYSTEM_STARTED")
check("publish 2 events", len(ev.get_publish_names()) == 2)
check("subscribe 1", ev.subscribe == ["SYSTEM_STARTED"])
check("publish names", ev.get_publish_names() == ["DOCUMENT_CREATED", "DOCUMENT_UPDATED"])

# [4] Health Contract
print("\n[4] HEALTH CONTRACT")
hc = HealthContract(system_id="DMS", endpoint="/health", interval=10, timeout=5)
hc.add_dependency("CORE", "/health", 5)
hc.add_dependency("DATABASE", "/health", 5)
check("2 dependencies", len(hc.dependencies) == 2)
check("dependency names", [d.name for d in hc.dependencies] == ["CORE", "DATABASE"])

# [5] Lifecycle Contract
print("\n[5] LIFECYCLE CONTRACT")
lc = LifecycleContract(system_id="DMS")
lc.add_transition("DISCOVERED", "start", "RUNNING")
lc.add_transition("RUNNING", "stop", "STOPPED")
check("can start from DISCOVERED", lc.can_action("DISCOVERED", "start"))
check("can stop from RUNNING", lc.can_action("RUNNING", "stop"))
check("cannot stop from DISCOVERED", not lc.can_action("DISCOVERED", "stop"))
check("LIFECYCLE_STATES has RUNNING", "RUNNING" in lc.allowed_states)
check("LIFECYCLE_ACTIONS has restart", "restart" in lc.allowed_actions)

# [6] Dependency Contract
print("\n[6] DEPENDENCY CONTRACT")
dc = DependencyContract(system_id="DMS")
dc.add_dependency("CORE", "hard")
dc.add_dependency("DATABASE", "hard")
dc.add_dependency("SEARCH", "soft", optional=True)
check("3 dependencies", len(dc.dependencies) == 3)
check("hard deps = [CORE, DATABASE]", dc.get_hard_dependencies() == ["CORE", "DATABASE"])
other = {"CORE": ["DMS"]}
check("cycle detected", dc.has_cycle(other))
check("no cycle", not dc.has_cycle({"X": ["Y"]}))

# [7] Serialization
print("\n[7] SERIALIZATION")
for name, obj in [("API", api), ("PERM", perm), ("EVENT", ev),
                  ("HEALTH", hc), ("LIFECYCLE", lc), ("DEP", dc)]:
    check(f"{name} to_dict has system_id or base_path",
          "system_id" in obj.to_dict() or "base_path" in obj.to_dict())

print("\n" + "=" * 70)
print(f"KẾT QUẢ: {passed} PASSED, {failed} FAILED")
print("=" * 70)
sys.exit(0 if failed == 0 else 1)
