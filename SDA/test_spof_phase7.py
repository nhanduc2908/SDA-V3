# ============================================================
# test_spof_phase7.py - KIEM TRA PHASE 07 SPOF LAYER
# Verify request context, policy, decision, orchestration,
# workflow, verification, rollback
# ============================================================

import sys
import io
from pathlib import Path

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))

import importlib
spof = importlib.import_module("10_HUB.spof")

RequestContext = spof.RequestContext
PolicyEngine = spof.PolicyEngine
PolicyRule = spof.PolicyRule
DecisionEngine = spof.DecisionEngine
Orchestrator = spof.Orchestrator
WorkflowManager = spof.WorkflowManager
WorkflowStep = spof.WorkflowStep
VerificationService = spof.VerificationService
RollbackManager = spof.RollbackManager

passed = 0
failed = 0

def check(name, cond):
    global passed, failed
    if cond:
        passed += 1
        print(f"  OK {name}")
    else:
        failed += 1
        print(f"  FAIL {name}")

print("=" * 70)
print("KIEM TRA PHASE 07 - SPOF LAYER")
print("=" * 70)

# [1] Request Context
print("\n[1] REQUEST CONTEXT")
ctx = RequestContext(source="ARI", action="ACCOUNT.RISK_HIGH", payload={"risk": "HIGH", "account": "ACC-1"}, actor={"id": "u1", "role": "analyst"})
check("source=ARI", ctx.source == "ARI")
check("action", ctx.action == "ACCOUNT.RISK_HIGH")
check("get payload", ctx.get("risk") == "HIGH")
check("actor_role analyst", ctx.actor_role() == "analyst")
d = ctx.to_dict()
ctx2 = RequestContext.from_dict(d)
check("roundtrip", ctx2.source == "ARI" and ctx2.request_id == ctx.request_id)

# [2] Policy
print("\n[2] POLICY")
policy = PolicyEngine()
policy.add_rule_simple("block_high_risk", "*/ACCOUNT.RISK_HIGH", "block", priority=100,
                       condition=lambda c: c["payload"].get("risk") == "HIGH",
                       description="Block HIGH risk account events")
policy.add_rule_simple("notify_med", "*/ACCOUNT.RISK_MEDIUM", "notify", priority=50)
res = policy.evaluate({"action": "ACCOUNT.RISK_HIGH", "source": "ARI", "payload": {"risk": "HIGH"}})
check("block high risk", res["matched"] and res["action"] == "block")
res2 = policy.evaluate({"action": "OTHER", "source": "X", "payload": {}})
check("allow default", not res2["matched"] and res2["action"] == "allow")
check("policy count 2", policy.count() == 2)

# [3] Decision
print("\n[3] DECISION")
dec_engine = DecisionEngine()
dec = dec_engine.decide(ctx.request_id, ctx.action, res)
check("decision deny", not dec.allowed() and dec.decision == "deny")
dec_allow = dec_engine.decide("r2", "OTHER", {"matched": False, "action": "allow"})
check("decision allow", dec_allow.allowed())
check("decision history", dec_engine.count() == 2)

# [4] Orchestrator
print("\n[4] ORCHESTRATOR")
orchestrator = Orchestrator(policy=policy, decision=dec_engine)
orchestrator.register_action("LOCK_ACCOUNT", lambda p: {"locked": p.get("account")})
# Test denied path
result = orchestrator.handle(RequestContext(source="ARI", action="ACCOUNT.RISK_HIGH", payload={"risk": "HIGH", "account": "A"}))
check("orchestrator denied", result["status"] == "denied")
# Test allow path with handler
orchestrator2 = Orchestrator()
orchestrator2.register_action("LOCK_ACCOUNT", lambda p: {"locked": p.get("account")})
result2 = orchestrator2.handle(RequestContext(source="SPO", action="LOCK_ACCOUNT", payload={"account": "A-100"}))
check("orchestrator executed", result2["status"] == "executed" and result2["execution_result"]["locked"] == "A-100")

# [5] Workflow
print("\n[5] WORKFLOW")
wf = WorkflowManager()
steps = [
    WorkflowStep("validate", handler=lambda c: {"ok": True}),
    WorkflowStep("process", handler=lambda c: {"done": True}),
]
wid = wf.create_workflow(steps)
wres = wf.run(wid, {"x": 1})
check("workflow success", wres["success"] and len(wres["executed"]) == 2)
# Workflow with failing step
steps2 = [
    WorkflowStep("step1", handler=lambda c: {"ok": True}, rollback=lambda c: None),
    WorkflowStep("step2", handler=lambda c: (_ for _ in ()).throw(RuntimeError("boom")), rollback=lambda c: None),
]
wid2 = wf.create_workflow(steps2)
wres2 = wf.run(wid2, {"x": 1})
check("workflow fail + rollback", not wres2["success"] and wres2["failed_step"] == "step2")

# [6] Verification
print("\n[6] VERIFICATION")
ver = VerificationService()
ver.add_pre_check(lambda p: p.get("amount", 0) > 0)
ver.add_pre_check(lambda p: p.get("account") is not None)
check("pre pass", ver.verify_pre({"amount": 100, "account": "A"})["status"] == "pass")
check("pre fail", ver.verify_pre({"amount": 0, "account": None})["status"] == "fail")
ver.add_post_check(lambda r: r.get("success") is True)
check("post pass", ver.verify_post({"success": True})["status"] == "pass")

# [7] Rollback
print("\n[7] ROLLBACK")
rb = RollbackManager()
rb.register("op1", lambda c: None)
rb_result = rb.rollback("op1", {"x": 1})
check("rollback success", rb_result["success"])
rb_result2 = rb.rollback("op_missing", {})
check("rollback noop", not rb_result2["success"])
check("rollback history", rb.count() == 1)

print("\n" + "=" * 70)
print(f"KET QUA: {passed} PASSED, {failed} FAILED")
print("=" * 70)
sys.exit(0 if failed == 0 else 1)
