
from __future__ import annotations

from typing import Dict

from quectosoft_admin_legal.agents.base import DeptAgentContext
from quectosoft_admin_legal.models.dept_activities import LegalDomain, AdminDomain
from quectosoft_admin_legal.agents.domain_agents import (
    LEGAL_AGENT_CLASS_MAP,
    ADMIN_AGENT_CLASS_MAP,
)


def route_legal_request(org_id: str, domain: str, objective: str, impact_band: str = "medium") -> Dict[str, object]:
    try:
        dom = LegalDomain(domain)
    except ValueError:
        return {"success": False, "data": {"error": "invalid_domain", "domain": domain}, "raid": []}

    agent_cls = LEGAL_AGENT_CLASS_MAP[dom]
    agent = agent_cls()

    ctx = DeptAgentContext(org_id=org_id, project_id=None, actor="system")
    result = agent.run(ctx, objective, impact_band=impact_band)

    return {
        "success": result.success,
        "data": result.data,
        "raid": [
            {
                "id": r.id,
                "category": r.category,
                "description": r.description,
                "score": r.score,
                "level": r.level,
            }
            for r in result.raid
        ],
    }


def route_admin_request(org_id: str, domain: str, objective: str, impact_band: str = "medium") -> Dict[str, object]:
    try:
        dom = AdminDomain(domain)
    except ValueError:
        return {"success": False, "data": {"error": "invalid_domain", "domain": domain}, "raid": []}

    agent_cls = ADMIN_AGENT_CLASS_MAP[dom]
    agent = agent_cls()

    ctx = DeptAgentContext(org_id=org_id, project_id=None, actor="system")
    result = agent.run(ctx, objective, impact_band=impact_band)

    return {
        "success": result.success,
        "data": result.data,
        "raid": [
            {
                "id": r.id,
                "category": r.category,
                "description": r.description,
                "score": r.score,
                "level": r.level,
            }
            for r in result.raid
        ],
    }
