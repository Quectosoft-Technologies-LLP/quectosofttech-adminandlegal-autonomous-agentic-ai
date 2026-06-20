
from quectosoft_admin_legal.workflows.dept_router import route_legal_request, route_admin_request


def test_route_legal_request_corporate_governance():
    out = route_legal_request(
        org_id="org_1",
        domain="corporate_governance",
        objective="Set up annual corporate compliance calendar",
    )
    assert out["success"] is True
    exec_plan = out["data"]["execution_plan"]
    assert exec_plan["domain"] == "corporate_governance"
    assert exec_plan["workstreams"]


def test_route_admin_request_facilities():
    out = route_admin_request(
        org_id="org_1",
        domain="facilities",
        objective="Plan workspace expansion for next 200 employees",
    )
    assert out["success"] is True
    exec_plan = out["data"]["execution_plan"]
    assert exec_plan["domain"] == "facilities"
    assert exec_plan["workstreams"]


def test_route_legal_invalid_domain():
    out = route_legal_request(org_id="org_1", domain="unknown_legal", objective="Something")
    assert out["success"] is False
    assert out["data"]["error"] == "invalid_domain"


def test_route_admin_invalid_domain():
    out = route_admin_request(org_id="org_1", domain="unknown_admin", objective="Something")
    assert out["success"] is False
    assert out["data"]["error"] == "invalid_domain"
