import time
import os
from agent_registry import AgentRegistry, AgentStatus
from verify_audit_log import verify

def test_registry_flow():
    if os.path.exists("data/mendel_system.db"): os.remove("data/mendel_system.db")
    if os.path.exists("data/audit_trace.log"): os.remove("data/audit_trace.log")
    if os.path.exists("data/SYSTEM_KILL_SWITCH.lock"): os.remove("data/SYSTEM_KILL_SWITCH.lock")

    registry = AgentRegistry()
    print("[TEST] Registriere Researcher & Publisher...")
    registry.register_agent("RESEARCHER_01", "RESEARCHER", ["web_search", "trend_analyzer"])
    registry.register_agent("PUBLISHER_01", "PUBLISHER", ["kdp_uploader"])

    print("[TEST] Setze RESEARCHER_01 auf WORKING...")
    registry.update_status("RESEARCHER_01", AgentStatus.WORKING, task_id="TASK-9982")

    available = registry.list_available_agents()
    assert len(available) == 1 and available[0]["agent_id"] == "PUBLISHER_01"

    print("[TEST] Simuliere Stale Heartbeat...")
    time.sleep(1.2)
    stale = registry.check_heartbeats(timeout_seconds=1.0)
    assert "PUBLISHER_01" in stale

    print("[TEST] Verifiziere Hash-Chain...")
    assert verify() == True
    print("[SUCCESS] AgentRegistry Test & Governance erfolgreich bestanden!")

if __name__ == "__main__":
    test_registry_flow()
