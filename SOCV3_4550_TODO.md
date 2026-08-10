# 📋 TODO — SDA 45–54 KẾ HOẠCH TRIỂN KHAI CHÍNH THỨC (v3.0)

> Kiến trúc baseline v3.0 — Lock Control Plane trước, triển khai theo dependency.
> Mở rộng 45–54: thêm 4 Control Support Systems (51_CMS, 52_EMS, 53_DGS, 54_VGS).
> **Thứ tự bắt buộc:** HUB → Contract → SPOF → PMS → SPO → AIMS → SRP → IDCS → DCS → CMS → EMS → DGS → VGS → GUI → Test → Validation

```text
A — 10_HUB Integration
        │
        ▼
B — System Contracts
        │
        ▼
C — SPOF Control Layer
        │
        ▼
D — 45–50 Services
        │
        ▼
E — Dynamic GUI
        │
        ▼
F — Integration Test
        │
        ▼
G — System Validation
```

---

# PHASE A — 10_HUB INTEGRATION (Control Plane)

> **Mục tiêu:** HUB phải nhận diện được 49 hệ thống TRƯỚC khi chạy các service mới.

- [x] **A0 Systems Config** — 4 nhóm mới (`platform`, `secureops`, `doctintel`, `ctrlops`) + 11 hệ thống 45–54 (COUNT=53 verified)
- [x] **A1 Manifest Generator** — prefix permission `PLT/SRO/DCI/CTRL` cho nhóm mới (verified)
- [x] **A2 Navigation** — group meta `🧠/🔐/🧬/🎛️` trong `MenuBuilder` + `get_group_order()`
- [x] **A3 RBAC** — thêm 10 hệ thống mới vào `Authorization.SYSTEM_GROUP_PREFIX`:
  - [x] `SPO→PLT`, `PMS→PLT`, `AIMS→PLT`
  - [x] `SRP→SRO`
  - [x] `IDCS→DCI`, `DCS→DCI`
  - [x] `CMS→CTRL`, `EMS→CTRL`, `DGS→CTRL`, `VGS→CTRL`
  - [x] Làm SRP privileged (chỉ admin roles, user/guest ẩn) — `test_rbac_4550.py` PASS (10/10 OK)
- [ ] **A4 Health Discovery** — HUB health-check 53 hệ thống (healthy/degraded/offline)
- [ ] **A5 Service Discovery** — HUB discover + register 53 service
- [ ] **A6 Lifecycle Registry** — HUB quản lý lifecycle (start/stop/restart/enable/disable)
- [ ] **A7 Event Registration** — HUB đăng ký events của 45–54
- [ ] **A8 Dependency Registry** — HUB registry dependency graph 45–54
- [ ] **A9 Control Plane Validation** — HUB nhận diện đủ 53 hệ thống, cross-check

---

# PHASE B — SYSTEM CONTRACTS

> **Quy tắc:** Không có manifest → không register → không xuất hiện sidebar → không được HUB gọi.
> Mỗi hệ thống 45–50 phải có: `manifest.json`, `config/`, `api/`, `health/`, `events/`, `permissions/`, `tests/`

- [ ] **B1** 45_SPO — manifest + config + api + health + events + permissions
- [ ] **B2** 46_PMS — manifest + config + api + health + events + permissions
- [ ] **B3** 47_AIMS — manifest + config + api + health + events + permissions
- [ ] **B4** 48_SRP — manifest + config + api + health + events + permissions
- [ ] **B5** 49_IDCS — manifest + config + api + health + events + permissions
- [ ] **B6** 50_DCS — manifest + config + api + health + events + permissions
- [ ] **B7** 51_CMS — manifest + config + api + health + events + permissions
- [ ] **B8** 52_EMS — manifest + config + api + health + events + permissions
- [ ] **B9** 53_DGS — manifest + config + api + health + events + permissions
- [ ] **B10** 54_VGS — manifest + config + api + health + events + permissions

```text
Ví dụ cấu trúc 45_SPO:
├── manifest.json
├── config/
├── core/  monitoring/  analysis/  prediction/
├── optimization/  simulation/  recommendation/  rollback/
├── api/  health/  events/  permissions/  tests/
```

---

# PHASE C — SPOF CONTROL LAYER

> **Lớp quan trọng nhất cần làm TRƯỚC business logic phức tạp.**
> ⚠️ Không để SPOF thành "God Object" — mỗi capability độc lập, giao tiếp bằng contract.

- [ ] **C1 Contracts** — unified request contract (request_id, system_id, actor, operation, context, policy, input, result, confidence, audit_id)
- [ ] **C2 Orchestration** — workflow xuyên hệ thống (DMS/FMS → IDCS → SDAIS → DCS → KMS → RMS → AUD)
- [ ] **C3 Policy** — actor → role → permission → resource → operation → policy → ALLOW/DENY/APPROVAL
- [ ] **C4 Decision** — kết hợp policy + health + risk + context + dependency + AI
- [ ] **C5 Workflow** — trigger → input → validation → dependency → approval → execution → verification → result → audit
- [ ] **C6 Context** — user + account + system + document + industry + history + dependency + policy + events
- [ ] **C7 Dependency** — dependency graph (phân tích sự cố, ảnh hưởng, recovery, tối ưu)
- [ ] **C8 Impact** — impact analysis trước thay đổi
- [ ] **C9 Digital Twin** — trạng thái logic toàn SDA (status, version, health, deps, resources, config, security, performance, risk)
- [ ] **C10 Resource Intelligence** — CPU, RAM, GPU, Disk, Network, DB, Redis, Queue, Workers, AI, Storage (cấp cho 45_SPO)
- [ ] **C11 Verification** — BEFORE → ACTION → AFTER → COMPARE → VERIFY
- [ ] **C12 Rollback** — snapshot, change_id, previous/new state, rollback plan, verification
- [ ] **C13 AI Governance** — model, version, prompt, dataset, inference, confidence, latency, cost, evaluation, audit (evidence + confidence + model_version)
- [ ] **C14 Events** — unified event bus (SYSTEM.*, ACCOUNT.*, DOCUMENT.*, CLASSIFICATION.*, INTEGRITY.*, OPTIMIZATION.*, RECOVERY.*, WORKFLOW.*, AI.*, POLICY.*)
- [ ] **C15 Audit** — audit xuyên hệ thống
- [ ] **C16 Automation** — tự động tác vụ an toàn; KHÔNG tự động thao tác phá hủy/đặc quyền khi chưa có policy/approval

---

# PHASE D — 45–50 SERVICES

> **Thứ tự khớp dependency graph: PMS → SPO → AIMS → SRP → IDCS → DCS**

## Dependency Graph
```text
           10_HUB
              │
              ▼
             SPOF
              │
     ┌────────┼────────┐
     │        │        │
     ▼        ▼        ▼
  46_PMS   47_AIMS   45_SPO
     │        │        │
     └───┬────┴────┬───┘
         │         │
         ▼         ▼
      48_SRP   Resource Layer
         │
     ┌───┴───┐
     ▼       ▼
  49_IDCS  50_DCS
     │       │
     └───┬───┘
         ▼
       SDAIS
```

## D1 — 46_PMS (Platform Management System) — LÀM TRƯỚC
- [ ] `46_PMS/` + `__init__.py` + service
- [ ] registry/ (system, service, component) + lifecycle/ (start, stop, restart, manager)
- [ ] dependency/, configuration/, version/, deployment/, health/, inventory/, change/, impact/
- [ ] Chức năng PMS-001..018 + lifecycle 8 trạng thái
- [ ] Health + metrics + events (`SYSTEM.VERSION_CHANGED`, `SYSTEM.HEALTH_CHANGED`)

## D2 — 45_SPO (System Performance & Optimization) — cần PMS/Health/Resource
- [ ] `45_SPO/` + `__init__.py` + service
- [ ] core/ (optimizer, profiler, baseline, scorer) + monitoring/ (cpu, memory, disk, network, gpu, process)
- [ ] analysis/ (bottleneck, anomaly, correlation, trend) + prediction/ (resource, load, capacity)
- [ ] optimization/ (cpu, memory, queue, worker, database) + simulation/, recommendation/, rollback/
- [ ] Chu trình 10 bước (COLLECT→...→LEARN) + Chức năng SPO-001..014
- [ ] Health + metrics + events (`OPTIMIZATION.RECOMMENDED`, `OPTIMIZATION.COMPLETED`)

## D3 — 47_AIMS (Account Intelligence & Management) — cần Control Plane
- [ ] `47_AIMS/` + `__init__.py` + service
- [ ] account/, profile/, lifecycle/, session/, activity/, risk/, privilege/, recovery/, audit/, analytics/
- [ ] Chức năng AIM-001..016 + 6 account state + risk engine
- [ ] Health + metrics + events (`ACCOUNT.CREATED`, `ACCOUNT.RISK_CHANGED`)

## D4 — 48_SRP (Secure Recovery & Protection) — cần PMS + Audit + Policy
- [ ] `48_SRP/` + `__init__.py` + service
- [ ] incident/, diagnosis/, recovery/, backup/, restore/, rollback/, disaster_recovery/, break_glass/, verification/, audit/
- [ ] Chức năng SRP-001..014 + recovery flow
- [ ] Break-glass KHÔNG phải backdoor: REQUEST → REASON → APPROVAL → TEMP PRIV → ACTION → AUDIT → AUTO EXPIRATION
- [ ] Health + metrics + events (`RECOVERY.REQUESTED`, `RECOVERY.COMPLETED`)

## D5 — 49_IDCS (Industry Document Classification) — cần Context
- [ ] `49_IDCS/` + `__init__.py` + service
- [ ] ingestion/, extraction/, taxonomy/, classification/, metadata/, entity/, tagging/, confidence/, human_review/, versioning/
- [ ] Chức năng IDC-001..015 + taxonomy động (Industry→Sector→Domain→Sub-domain→Topic)
- [ ] Health + metrics + events (`DOCUMENT.CLASSIFIED`)

## D6 — 50_DCS (Document Integrity & Similarity) — dùng classification/context từ 49
- [ ] `50_DCS/` + `__init__.py` + service
- [ ] fingerprint/, exact_match/, near_duplicate/, text_similarity/, semantic_similarity/, section_analysis/, version_analysis/, source_matching/, evidence/, reports/, review/
- [ ] Chức năng DCS-001..014 + pipeline (FILE→HASH→EXTRACT→NORMALIZE→EXACT→NEAR→SEMANTIC→EVIDENCE→REPORT→REVIEW)
- [ ] Phương pháp: SHA-256, TF-IDF, Cosine, N-gram, MinHash, Embedding, Semantic Search (kèm evidence + method)
- [ ] Health + metrics + events (`INTEGRITY.SIMILARITY_DETECTED`)

## D7 — 51_CMS (Configuration Management System) — Control Support
- [ ] `51_CMS/` + `__init__.py` + service
- [ ] config_items/, baselines/, changes/, releases/, auditing/, versioning/
- [ ] Chức năng CMS-001..012 + config item lifecycle
- [ ] Health + metrics + events (`CONFIG.CHANGED`, `RELEASE.PROMOTED`)

## D8 — 52_EMS (Event Management System) — Control Support
- [ ] `52_EMS/` + `__init__.py` + service
- [ ] ingestion/, correlation/, dedup/, routing/, escalation/, response/, incident_link/, analytics/
- [ ] Chức năng EMS-001..014 + event correlation engine
- [ ] Health + metrics + events (`EVENT.RECEIVED`, `EVENT.CORRELATED`, `INCIDENT.CREATED`)

## D9 — 53_DGS (Dependency & Graph System) — Control Support
- [ ] `53_DGS/` + `__init__.py` + service
- [ ] graph/, topology/, dependency/, impact/, discovery/, visualization/, cycle_detection/, propagation/
- [ ] Chức năng DGS-001..013 + dependency graph lifecycle
- [ ] Health + metrics + events (`GRAPH.UPDATED`, `DEPENDENCY.CHANGED`, `CYCLE.DETECTED`)

## D10 — 54_VGS (Validation & Governance System) — Control Support
- [ ] `54_VGS/` + `__init__.py` + service
- [ ] validation/, compliance/, policy/, approval/, governance/, reporting/, risk/, enforcement/
- [ ] Chức năng VGS-001..013 + validation pipeline (schema→contract→compliance→policy→approval)
- [ ] Health + metrics + events (`VALIDATION.PASSED`, `VALIDATION.FAILED`, `GOVERNANCE.APPROVED`)

---

# PHASE E — DYNAMIC GUI

> **Quy tắc:** Không hard-code sidebar. Nếu permission = DENY → menu không render.

- [ ] **E1 Dynamic Sidebar** — Registry → Manifest → RBAC → Health → Navigation Registry → Sidebar Builder → GUI
- [ ] **E2 Health UI** — hiển thị 🟢 HEALTHY / 🟡 DEGRADED / 🔴 UNHEALTHY / ⚫ OFFLINE / ⚪ UNKNOWN
- [ ] **E3 Permission UI** — menu render theo quyền (mỗi system có `permissions/`)
- [ ] **E4 System Dashboard** — `systems_dashboard.py` + `system_registry.py` hiển thị đủ 49 hệ thống
- [ ] **E5 Operations UI** — Health/Events/Workflows/Audit

```text
SDA
├── Platform → 46 PMS
├── Optimization → 45 SPO
├── Accounts → 47 AIMS
├── Recovery → 48 SRP
├── Documents → 49 IDCS + 50 DCS
└── Operations → Health/Events/Workflow/Audit
```

---

# PHASE F — INTEGRATION TEST

- [ ] **F1 Control Plane** — update `test_hub_control_plane.py` verify 49 hệ thống
- [ ] **F2 RBAC** — verify SRP ẩn với user/guest, hiện admin; PLT/SRO/DCI permissions
- [ ] **F3 Service Smoke** — update `test_services_smoke.py` (6 service 45–50)
- [ ] **F4 SPOF** — smoke test orchestration/policy/decision/workflow/context/verification
- [ ] **F5 Integration** — end-to-end 10_HUB ↔ SPOF ↔ 45–50
- [ ] **F6 E2E** — full flow (upload → classify → similar → report → audit)

## Ma trận test
| System | Unit | API | RBAC | Event | Health | Integration | E2E |
| ------ | ---- | --- | ---- | ----- | ------ | ----------- | --- |
| 45     |      |     |      |       |        |             |     |
| 46     |      |     |      |       |        |             |     |
| 47     |      |     |      |       |        |             |     |
| 48     |      |     |      |       |        |             |     |
| 49     |      |     |      |      |       |        |             |     |
| 50     |      |     |      |       |        |             |     |
| SPOF   |      |     |      |       |        |             |     |

---

# PHASE G — FINAL VALIDATION

- [ ] **G1 Architecture** — lock kiến trúc, đúng dependency graph
- [ ] **G2 Security** — RBAC + 48_SRP break-glass có kiểm soát (không backdoor)
- [ ] **G3 Performance** — SPO metrics, resource intelligence
- [ ] **G4 Recovery** — 48_SRP recovery/rollback/DR
- [ ] **G5 Production Readiness** — 18 tiêu chí DONE cho mỗi hệ thống

## Validation toàn hệ thống
```text
SDA → 10_HUB → Registry Scan → 49 Systems → Manifest → Dependency → Health
→ RBAC → API → Event → Sidebar → SPOF → 45–50 Integration → FINAL REPORT
```

---

# TIÊU CHUẨN "DONE" (mỗi hệ thống 45–50)

> ⚠️ **KHÔNG dùng tiêu chí "file đã tạo" làm tiêu chí hoàn thành.**

```text
[ ] Manifest      [ ] Registry     [ ] Config     [ ] Core
[ ] API           [ ] Health       [ ] Metrics    [ ] Events
[ ] RBAC          [ ] Audit        [ ] Logging    [ ] Error Handling
[ ] Validation    [ ] Tests        [ ] Integration[ ] GUI
[ ] Documentation [ ] Recovery
```

---

# TRẠNG THÁI TỔNG QUAN

```text
A — HUB
├── A0 Systems Config ✅    ├── A1 Manifest Gen ✅  ├── A2 Navigation ✅
├── A3 RBAC ✅ (45-54)     ├── A4 Discovery ⏳      ├── A5 Health ⏳
├── A6 Lifecycle ⏳         ├── A7 Dependency ⏳     ├── A8 Event ⏳
└── A9 Validation ⏳

B — CONTRACTS (B1–B10) ⏳
C — SPOF (C1–C16) ⏳
D — SERVICES (PMS→SPO→AIMS→SRP→IDCS→DCS→CMS→EMS→DGS→VGS) ⏳
E — GUI (E1–E5) ⏳
F — TEST (F1–F6) ⏳
G — VALIDATION (G1–G5) ⏳
```

> **Nguyên tắc quan trọng nhất:** Không tạo hàng loạt file 45–54 trước khi **A4–A9** và **C1 Contracts** được khóa. Lock Control Plane + SPOF Contracts trước, sau đó triển khai theo dependency: **HUB → Contract → SPOF → PMS → SPO → AIMS → SRP → IDCS → DCS → CMS → EMS → DGS → VGS → GUI → Test → Validation**.
