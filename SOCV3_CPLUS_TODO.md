# 📋 TODO — SDA C+ IMPLEMENTATION (10_HUB → 55_SVA)

> Kiến trúc C+ chính thức. Thứ tự bắt buộc theo dependency:
> BASELINE → HUB → REGISTRY → DISCOVERY → HEALTH → LIFECYCLE → DEPENDENCY → EVENT → CONTRACT → SPOF → 46_PMS → 45_SPO → 47_AIMS → 48_SRP → 49_IDCS → 50_DCS → 51_CMS → 52_COS → 53_CIS → 54_VGS → 55_SVA → GUI → INTEGRATION → PRODUCTION

```text
Phạm vi hệ thống:
  43 hệ thống cũ (01-44)
+ 45-54 (10 hệ thống Intelligence/Control Support)
+ 55_SVA (Validation & Assurance)
= 54 hệ thống + HUB
```

---

# PHASE 01 — CONTROL PLANE FOUNDATION

> Tập trung `10_HUB`. Fix gaps + hoàn thiện các registry.

- [x] Fix `ManifestGenerator.GROUP_PERMISSION_PREFIX` — thêm `ctrlops→CTRL`, `sva→SVA`
- [x] Fix `MenuBuilder.GROUP_META` — thêm `ctrlops` group (`🎛️ Control Operations`), `sva`
- [x] Fix `NavigationRegistry.get_group_order()` — thêm `ctrlops`, `sva` vào thứ tự chuẩn
- [x] Thêm `event_registry.py` — đăng ký event types
- [x] Thêm `dependency_registry.py` — registry dependency graph
- [x] Cập nhật `registry/__init__.py` export 2 registry mới
- [x] Cập nhật `control_plane.py` integrate event_registry + dependency_registry
- [x] Cập nhật `test_hub_control_plane.py` verify đủ systems

# PHASE 02 — MANIFEST + CONFIG

- [x] Chuẩn hóa manifest (id, name, version, type, status, owner, group, dependencies, subsystems, apis, events, permissions, health, lifecycle)
- [x] Thêm cấu hình `hub_config.py`, `system_config.py`, `constants.py`
- [x] Mở rộng `SystemContract` — thêm type, status, owner, subsystems, apis, lifecycle (backward compatible)
- [x] Thêm `configs/hub_config.json` — config mặc định cho HUB loader
- [x] Verify Control Plane vẫn hoạt động (53 systems, 14 groups, RBAC/nav/health/lifecycle/events/API PASS)

# PHASE 03 — DISCOVERY + HEALTH

- [x] Hoàn thiện discovery (scanner, system_discovery, manifest_loader)
- [x] Hoàn thiện health (health_checker, health_registry, health_scheduler, health_status)
- [x] Thêm `ManifestLoader`, `SystemDiscovery` — nạp/parse manifest + discovery tổng hợp
- [x] Thêm `HealthStatus` (chuẩn hóa online/degraded/offline/unknown + score/icon/color)
- [x] Thêm `HealthScheduler` — lập lịch kiểm tra sức khỏe định kỳ (thread nền)
- [x] Verify: SystemDiscovery discover 53 systems, HealthStatus/HealthScheduler hoạt động

# PHASE 04 — LIFECYCLE + DEPENDENCY

- [x] Thêm state_machine, lifecycle_states cho lifecycle
- [x] Thêm dependency_graph, dependency_resolver, impact_analyzer, topology
- [x] Integrate StateMachine vào LifecycleManager (start/stop/restart/enable/disable/reload)
- [x] Verify `test_hub_control_plane.py` PASS (53 systems, dependency ok, lifecycle start/stop hoạt động)

> **LƯU Ý:** Trong quá trình cleanup `</content>` tags, các file lifecycle/dependency bị rỗng (1 byte). Đã recreate đầy đủ:
> - `lifecycle/`: state_machine.py, lifecycle_states.py, lifecycle_manager.py, __init__.py
> - `dependency/`: dependency_graph.py, dependency_resolver.py, impact_analyzer.py, topology.py, __init__.py
> - Dependency từ `constants.py` (LIFECYCLE_STATES, LIFECYCLE_ACTIONS) đã được giữ nguyên.

# PHASE 05 — EVENT BUS

- [x] Thêm event_router, event_handler, event_store
- [x] Chuẩn hóa event types (SYSTEM_STARTED, SYSTEM_STOPPED, HEALTH_CHANGED...) — đã có trong constants.py
- [x] Integrate EventRouter/EventHandler/EventStore vào control_plane.py
- [x] Hỗ trợ wildcard "*" subscriber trong LocalEventBus (mọi event → event_store)
- [x] Verify `test_hub_control_plane.py` PASS (event bus delivered=2, control plane 53 systems hoạt động)

# PHASE 06 — CONTRACT LAYER

- [x] system_contract
- [x] api_contract
- [x] event_contract
- [x] health_contract
- [x] permission_contract
- [x] lifecycle_contract
- [x] dependency_contract
- [x] Verify `test_contracts_phase6.py` PASS (28 checks) + `test_hub_control_plane.py` PASS (53 systems)

# PHASE 07 — SPOF

- [x] request_context.py — RequestContext
- [x] policy.py — PolicyEngine, PolicyRule
- [x] decision.py — DecisionEngine, Decision
- [x] orchestrator.py — Orchestrator (RECEIVE -> CONTEXT -> POLICY -> DECISION -> EXECUTE -> VERIFY -> ROLLBACK)
- [x] workflow.py — WorkflowManager, WorkflowStep
- [x] verification.py — VerificationService (pre/post checks)
- [x] rollback.py — RollbackManager
- [x] Integrate SPOF into control_plane.py (spof_policy + orchestrator)
- [x] Verify `test_spof_phase7.py` PASS (21 checks) + `test_hub_control_plane.py` PASS (53 systems)

# PHASE 08 — 45–50 + 12 SUBSYSTEMS

- [x] 46_PMS (SRO + DGI) — pms_service.py, core.py, __init__.py
- [x] 45_SPO (RIO + PEO) — spo_service.py, __init__.py
- [x] 47_AIMS (ALM + ARI) — aims_service.py, __init__.py
- [x] 48_SRP (IRM + DRR) — srp_service.py, __init__.py
- [x] 49_IDCS (DTE + DCI) — idcs_service.py, __init__.py
- [x] 50_DCS (DFE + SSE) — dcs_service.py, __init__.py
- [x] Smoke test `test_4554_smoke.py` PASS (10/10 systems 45-54 healthy)

# PHASE 09 — 51–54 CONTROL SUPPORT

- [x] 51_CMS (Configuration Management) — cms_service.py, __init__.py
- [x] 52_EMS (Event Management) — ems_service.py, __init__.py
- [x] 53_DGS (Dependency & Graph) — dgs_service.py, __init__.py
- [x] 54_VGS (Validation & Governance) — vgs_service.py, __init__.py
- [x] Verify Control Plane: 53 systems + 56 permissions + RBAC PLT/SRO/DCI/CTRL prefix PASS

# PHASE 10 — 55_SVA

- [ ] validators, assurance, drift, regression, scoring, reports

# PHASE 11 — 06_GUI

- [ ] Dynamic Sidebar, Dashboard, System Detail

# PHASE 12 — FULL INTEGRATION

- [ ] Smoke test, integration test, failure test, performance

# PHASE 13 — PRODUCTION READINESS

- [ ] Security, Reliability, Observability, Documentation

---

# TRẠNG THÁI TỔNG QUAN

```text
P01 HUB Foundation ✅
P02 Manifest/Config ✅
P03 Discovery/Health ✅
P04 Lifecycle/Dependency ✅
P05 Events ✅
P06 Contracts ✅
P07 SPOF ✅
P08 45-50 (PMS→SPO→AIMS→SRP→IDCS→DCS) ✅
P09 51-54 (CMS→EMS→DGS→VGS) ✅
P10 55_SVA ⏳
P11 GUI ⏳
P12 Integration ⏳
P13 Production ⏳
```

> **Nguyên tắc:** Không đánh dấu DONE chỉ vì file đã tạo. Mỗi task: TODO → IN_PROGRESS → IMPLEMENTED → TESTED → VALIDATED.
