
from __future__ import annotations

from typing import Any, Dict, Mapping, Type

from .base import DeptBaseAgent, DeptAgentContext, DeptAgentResult, RaidEntry
from quectosoft_admin_legal.models.dept_activities import (
    LegalDomain,
    AdminDomain,
    LEGAL_DOMAIN_ACTIVITIES,
    ADMIN_DOMAIN_ACTIVITIES,
)


class LegalDeptAgent(DeptBaseAgent):
    domain: LegalDomain

    def __init__(self, name: str, domain: LegalDomain):
        super().__init__(name=name)
        self.domain = domain

    def run(self, ctx: DeptAgentContext, objective: str, impact_band: str = "medium") -> DeptAgentResult:
        if not objective:
            self.log_raid(
                RaidEntry(
                    id=f"{self.domain.value}_empty_objective",
                    category="issue",
                    description=f"{self.domain.value} agent received empty objective",
                    likelihood=2,
                    impact=3,
                    owner=self.name,
                )
            )
            return DeptAgentResult(success=False, data={"error": "empty_objective"}, raid=self.raid)

        domain_map: Mapping[str, Any] = LEGAL_DOMAIN_ACTIVITIES[self.domain]
        workstreams = [
            {"name": section, "activities": list(activities)}
            for section, activities in domain_map.items()
        ]

        plan: Dict[str, Any] = {
            "domain": self.domain.value,
            "objective": objective,
            "impact_band": impact_band,
            "workstreams": workstreams,
        }

        return DeptAgentResult(success=True, data={"execution_plan": plan}, raid=self.raid)


class AdminDeptAgent(DeptBaseAgent):
    domain: AdminDomain

    def __init__(self, name: str, domain: AdminDomain):
        super().__init__(name=name)
        self.domain = domain

    def run(self, ctx: DeptAgentContext, objective: str, impact_band: str = "medium") -> DeptAgentResult:
        if not objective:
            self.log_raid(
                RaidEntry(
                    id=f"{self.domain.value}_empty_objective",
                    category="issue",
                    description=f"{self.domain.value} agent received empty objective",
                    likelihood=2,
                    impact=3,
                    owner=self.name,
                )
            )
            return DeptAgentResult(success=False, data={"error": "empty_objective"}, raid=self.raid)

        domain_map: Mapping[str, Any] = ADMIN_DOMAIN_ACTIVITIES[self.domain]
        workstreams = [
            {"name": section, "activities": list(activities)}
            for section, activities in domain_map.items()
        ]

        plan: Dict[str, Any] = {
            "domain": self.domain.value,
            "objective": objective,
            "impact_band": impact_band,
            "workstreams": workstreams,
        }

        return DeptAgentResult(success=True, data={"execution_plan": plan}, raid=self.raid)


class CorporateGovernanceAgent(LegalDeptAgent):
    role = "legal_corporate_governance"

    def __init__(self, name: str = "corporate_governance_agent"):
        super().__init__(name=name, domain=LegalDomain.CORPORATE_GOVERNANCE)


class ContractsAgent(LegalDeptAgent):
    role = "legal_contracts"

    def __init__(self, name: str = "contracts_agent"):
        super().__init__(name=name, domain=LegalDomain.CONTRACTS)


class IPAagent(LegalDeptAgent):
    role = "legal_ip"

    def __init__(self, name: str = "ip_agent"):
        super().__init__(name=name, domain=LegalDomain.IP)


class PrivacySecurityAgent(LegalDeptAgent):
    role = "legal_privacy_security"

    def __init__(self, name: str = "privacy_security_agent"):
        super().__init__(name=name, domain=LegalDomain.PRIVACY_SECURITY)


class EmploymentLawAgent(LegalDeptAgent):
    role = "legal_employment_law"

    def __init__(self, name: str = "employment_law_agent"):
        super().__init__(name=name, domain=LegalDomain.EMPLOYMENT_LAW)


class LitigationAgent(LegalDeptAgent):
    role = "legal_litigation"

    def __init__(self, name: str = "litigation_agent"):
        super().__init__(name=name, domain=LegalDomain.LITIGATION)


class LegalRiskAgent(LegalDeptAgent):
    role = "legal_risk"

    def __init__(self, name: str = "legal_risk_agent"):
        super().__init__(name=name, domain=LegalDomain.LEGAL_RISK)


class RegulatoryAffairsAgent(LegalDeptAgent):
    role = "legal_regulatory_affairs"

    def __init__(self, name: str = "regulatory_affairs_agent"):
        super().__init__(name=name, domain=LegalDomain.REGULATORY_AFFAIRS)


class CorporateTransactionsAgent(LegalDeptAgent):
    role = "legal_corporate_transactions"

    def __init__(self, name: str = "corporate_transactions_agent"):
        super().__init__(name=name, domain=LegalDomain.CORPORATE_TRANSACTIONS)


class LegalOperationsAgent(LegalDeptAgent):
    role = "legal_operations"

    def __init__(self, name: str = "legal_operations_agent"):
        super().__init__(name=name, domain=LegalDomain.LEGAL_OPERATIONS)


class FacilitiesAgent(AdminDeptAgent):
    role = "admin_facilities"

    def __init__(self, name: str = "facilities_agent"):
        super().__init__(name=name, domain=AdminDomain.FACILITIES)


class AdminAssetsAgent(AdminDeptAgent):
    role = "admin_assets"

    def __init__(self, name: str = "admin_assets_agent"):
        super().__init__(name=name, domain=AdminDomain.ADMIN_ASSETS)


class AdminVendorAgent(AdminDeptAgent):
    role = "admin_vendor"

    def __init__(self, name: str = "admin_vendor_agent"):
        super().__init__(name=name, domain=AdminDomain.ADMIN_VENDOR)


class AdminProcurementAgent(AdminDeptAgent):
    role = "admin_procurement"

    def __init__(self, name: str = "admin_procurement_agent"):
        super().__init__(name=name, domain=AdminDomain.PROCUREMENT)


class TravelAgent(AdminDeptAgent):
    role = "admin_travel"

    def __init__(self, name: str = "travel_agent"):
        super().__init__(name=name, domain=AdminDomain.TRAVEL)


class WorkplaceServicesAgent(AdminDeptAgent):
    role = "admin_workplace_services"

    def __init__(self, name: str = "workplace_services_agent"):
        super().__init__(name=name, domain=AdminDomain.WORKPLACE_SERVICES)


class SecurityAdminAgent(AdminDeptAgent):
    role = "admin_security"

    def __init__(self, name: str = "security_admin_agent"):
        super().__init__(name=name, domain=AdminDomain.SECURITY_ADMIN)


class HSEAgent(AdminDeptAgent):
    role = "admin_hse"

    def __init__(self, name: str = "hse_agent"):
        super().__init__(name=name, domain=AdminDomain.HSE)


class EmployeeServicesAgent(AdminDeptAgent):
    role = "admin_employee_services"

    def __init__(self, name: str = "employee_services_agent"):
        super().__init__(name=name, domain=AdminDomain.EMPLOYEE_SERVICES)


class OfficeOperationsAgent(AdminDeptAgent):
    role = "admin_office_operations"

    def __init__(self, name: str = "office_operations_agent"):
        super().__init__(name=name, domain=AdminDomain.OFFICE_OPERATIONS)


class EventsAgent(AdminDeptAgent):
    role = "admin_events"

    def __init__(self, name: str = "events_agent"):
        super().__init__(name=name, domain=AdminDomain.EVENTS)


class SustainabilityAgent(AdminDeptAgent):
    role = "admin_sustainability"

    def __init__(self, name: str = "sustainability_agent"):
        super().__init__(name=name, domain=AdminDomain.SUSTAINABILITY)


LEGAL_AGENT_CLASS_MAP: Dict[LegalDomain, Type[LegalDeptAgent]] = {
    LegalDomain.CORPORATE_GOVERNANCE: CorporateGovernanceAgent,
    LegalDomain.CONTRACTS: ContractsAgent,
    LegalDomain.IP: IPAagent,
    LegalDomain.PRIVACY_SECURITY: PrivacySecurityAgent,
    LegalDomain.EMPLOYMENT_LAW: EmploymentLawAgent,
    LegalDomain.LITIGATION: LitigationAgent,
    LegalDomain.LEGAL_RISK: LegalRiskAgent,
    LegalDomain.REGULATORY_AFFAIRS: RegulatoryAffairsAgent,
    LegalDomain.CORPORATE_TRANSACTIONS: CorporateTransactionsAgent,
    LegalDomain.LEGAL_OPERATIONS: LegalOperationsAgent,
}


ADMIN_AGENT_CLASS_MAP: Dict[AdminDomain, Type[AdminDeptAgent]] = {
    AdminDomain.FACILITIES: FacilitiesAgent,
    AdminDomain.ADMIN_ASSETS: AdminAssetsAgent,
    AdminDomain.ADMIN_VENDOR: AdminVendorAgent,
    AdminDomain.PROCUREMENT: AdminProcurementAgent,
    AdminDomain.TRAVEL: TravelAgent,
    AdminDomain.WORKPLACE_SERVICES: WorkplaceServicesAgent,
    AdminDomain.SECURITY_ADMIN: SecurityAdminAgent,
    AdminDomain.HSE: HSEAgent,
    AdminDomain.EMPLOYEE_SERVICES: EmployeeServicesAgent,
    AdminDomain.OFFICE_OPERATIONS: OfficeOperationsAgent,
    AdminDomain.EVENTS: EventsAgent,
    AdminDomain.SUSTAINABILITY: SustainabilityAgent,
}
