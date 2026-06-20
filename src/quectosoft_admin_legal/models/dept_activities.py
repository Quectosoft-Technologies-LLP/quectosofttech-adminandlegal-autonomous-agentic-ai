
from __future__ import annotations

from enum import Enum
from typing import Dict, List, Mapping


class LegalDomain(str, Enum):
    CORPORATE_GOVERNANCE = "corporate_governance"
    CONTRACTS = "contracts"
    IP = "ip"
    PRIVACY_SECURITY = "privacy_security"
    EMPLOYMENT_LAW = "employment_law"
    LITIGATION = "litigation"
    LEGAL_RISK = "legal_risk"
    REGULATORY_AFFAIRS = "regulatory_affairs"
    CORPORATE_TRANSACTIONS = "corporate_transactions"
    LEGAL_OPERATIONS = "legal_operations"


class AdminDomain(str, Enum):
    FACILITIES = "facilities"
    ADMIN_ASSETS = "admin_assets"
    ADMIN_VENDOR = "admin_vendor"
    PROCUREMENT = "procurement"
    TRAVEL = "travel"
    WORKPLACE_SERVICES = "workplace_services"
    SECURITY_ADMIN = "security_admin"
    HSE = "hse"
    EMPLOYEE_SERVICES = "employee_services"
    OFFICE_OPERATIONS = "office_operations"
    EVENTS = "events"
    SUSTAINABILITY = "sustainability"


LEGAL_DOMAIN_ACTIVITIES: Mapping[LegalDomain, Mapping[str, List[str]]] = {
    LegalDomain.CORPORATE_GOVERNANCE: {
        "Corporate Governance & Compliance": [
            "Ensure compliance with applicable laws and regulations",
            "Maintain statutory records and corporate filings",
            "Support board meetings and governance processes",
            "Monitor regulatory changes impacting the business",
            "Develop and maintain compliance policies",
            "Conduct compliance audits and reviews",
            "Manage whistleblower and ethics programs",
        ],
    },
    LegalDomain.CONTRACTS: {
        "Contract Management": [
            "Draft, review, and negotiate customer contracts",
            "Draft and review vendor and supplier agreements",
            "Manage Master Service Agreements (MSA)",
            "Review Statements of Work (SOW)",
            "Draft Non-Disclosure Agreements (NDA)",
            "Review employment agreements",
            "Manage partnership and alliance contracts",
            "Maintain contract repository and lifecycle management",
        ],
    },
    LegalDomain.IP: {
        "Intellectual Property Management": [
            "Manage patents, trademarks, and copyrights",
            "Protect proprietary software and technologies",
            "Handle open-source software compliance",
            "Conduct IP due diligence",
            "Manage software licensing agreements",
            "Protect trade secrets and confidential information",
        ],
    },
    LegalDomain.PRIVACY_SECURITY: {
        "Data Privacy & InfoSec Legal Support": [
            "Ensure compliance with privacy regulations (GDPR, DPDP, CCPA, etc.)",
            "Review data processing agreements",
            "Support cybersecurity legal matters",
            "Manage cross-border data transfer requirements",
            "Conduct privacy impact assessments",
            "Handle breach notification requirements",
        ],
    },
    LegalDomain.EMPLOYMENT_LAW: {
        "Employment Law Support": [
            "Review HR policies and procedures",
            "Advise on employee relations issues",
            "Support disciplinary actions and terminations",
            "Handle labor law compliance",
            "Review compensation and benefits policies",
            "Manage workplace harassment and grievance cases",
        ],
    },
    LegalDomain.LITIGATION: {
        "Litigation & Dispute Management": [
            "Manage legal disputes and litigation",
            "Coordinate with external legal counsel",
            "Handle customer and vendor disputes",
            "Manage arbitration and mediation proceedings",
            "Respond to legal notices and claims",
            "Track litigation risks and costs",
        ],
    },
    LegalDomain.LEGAL_RISK: {
        "Legal Risk Management": [
            "Identify legal and regulatory risks",
            "Conduct legal risk assessments",
            "Develop risk mitigation strategies",
            "Support enterprise risk management initiatives",
            "Review insurance coverage from legal perspective",
        ],
    },
    LegalDomain.REGULATORY_AFFAIRS: {
        "Regulatory Affairs": [
            "Manage industry-specific regulatory compliance",
            "Handle government inquiries and investigations",
            "Coordinate regulatory audits",
            "Maintain licenses and registrations",
            "Ensure export control compliance",
        ],
    },
    LegalDomain.CORPORATE_TRANSACTIONS: {
        "M&A and Corporate Transactions": [
            "Conduct legal due diligence",
            "Support mergers and acquisitions",
            "Review investment agreements",
            "Manage corporate restructuring activities",
            "Support fundraising and financing transactions",
        ],
    },
    LegalDomain.LEGAL_OPERATIONS: {
        "Legal Operations": [
            "Manage legal budgets",
            "Maintain legal document repositories",
            "Track legal KPIs and metrics",
            "Manage external counsel relationships",
            "Implement legal technology solutions",
        ],
    },
}


ADMIN_DOMAIN_ACTIVITIES: Mapping[AdminDomain, Mapping[str, List[str]]] = {
    AdminDomain.FACILITIES: {
        "Facilities Management": [
            "Office infrastructure management",
            "Workspace planning and allocation",
            "Building maintenance coordination",
            "Utility management",
            "Office renovation and fit-out projects",
            "Space utilization management",
            "Parking management",
        ],
    },
    AdminDomain.ADMIN_ASSETS: {
        "Admin Asset Management": [
            "Procurement of office assets",
            "Asset tagging and inventory management",
            "Asset lifecycle management",
            "Asset disposal and retirement",
            "Furniture and equipment management",
            "Physical verification of assets",
        ],
    },
    AdminDomain.ADMIN_VENDOR: {
        "Admin Vendor Management": [
            "Manage facility and office service vendors",
            "Housekeeping vendor management",
            "Security service management",
            "Cafeteria and food service management",
            "Maintenance vendor coordination",
            "Service level monitoring",
            "Vendor performance evaluation",
        ],
    },
    AdminDomain.PROCUREMENT: {
        "Admin Procurement & Purchasing": [
            "Office supplies procurement",
            "Facility-related purchasing",
            "Purchase requisition processing",
            "Purchase order management",
            "Vendor quotation evaluation",
            "Procurement policy compliance",
        ],
    },
    AdminDomain.TRAVEL: {
        "Travel & Transportation Management": [
            "Employee travel coordination",
            "Hotel and accommodation arrangements",
            "Transport services management",
            "Fleet management (if applicable)",
            "Travel policy administration",
            "Visa and travel documentation support",
        ],
    },
    AdminDomain.WORKPLACE_SERVICES: {
        "Workplace Services": [
            "Reception management",
            "Visitor management",
            "Meeting room management",
            "Employee seating management",
            "Mail and courier services",
            "Event and conference support",
            "Employee helpdesk services",
        ],
    },
    AdminDomain.SECURITY_ADMIN: {
        "Security Administration": [
            "Physical security management",
            "Access control administration",
            "Visitor access management",
            "CCTV monitoring coordination",
            "Emergency response coordination",
            "Security audits and assessments",
            "Business continuity support",
        ],
    },
    AdminDomain.HSE: {
        "Health, Safety & Environment": [
            "Workplace safety compliance",
            "Emergency evacuation planning",
            "Fire safety management",
            "Occupational health initiatives",
            "Safety audits and inspections",
            "Environmental sustainability programs",
            "Waste management",
        ],
    },
    AdminDomain.EMPLOYEE_SERVICES: {
        "Employee Services": [
            "ID card management",
            "Employee onboarding logistics",
            "Employee offboarding support",
            "Accommodation support (where applicable)",
            "Employee welfare initiatives",
            "Cafeteria administration",
        ],
    },
    AdminDomain.OFFICE_OPERATIONS: {
        "Office Operations": [
            "Daily office administration",
            "Office policy implementation",
            "Office budget management",
            "Administrative reporting",
            "Business continuity planning",
            "Documentation and record management",
        ],
    },
    AdminDomain.EVENTS: {
        "Event Management": [
            "Town halls and employee events",
            "Leadership meetings",
            "Client visit coordination",
            "Training logistics support",
            "Corporate celebrations",
            "Offsite event management",
        ],
    },
    AdminDomain.SUSTAINABILITY: {
        "Sustainability & ESG Support": [
            "Energy management initiatives",
            "Green office programs",
            "Waste reduction initiatives",
            "Sustainability reporting support",
            "Environmental compliance monitoring",
        ],
    },
}
