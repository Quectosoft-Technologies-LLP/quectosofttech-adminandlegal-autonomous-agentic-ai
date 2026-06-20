
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional


RiskLevel = Literal["low", "medium", "high", "critical"]


@dataclass
class RaidEntry:
    id: str
    category: Literal["risk", "assumption", "issue", "dependency"]
    description: str
    likelihood: int
    impact: int
    owner: str
    status: Literal["open", "mitigating", "closed"] = "open"

    @property
    def score(self) -> int:
        return self.likelihood * self.impact

    @property
    def level(self) -> RiskLevel:
        s = self.score
        if s <= 6:
            return "low"
        if s <= 12:
            return "medium"
        if s <= 19:
            return "high"
        return "critical"


@dataclass
class DeptAgentContext:
    org_id: str
    project_id: Optional[str]
    actor: str
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class DeptAgentResult:
    success: bool
    data: Dict[str, Any]
    raid: List[RaidEntry]


class DeptBaseAgent:
    role: str = "dept_base"

    def __init__(self, name: str):
        self.name = name
        self._raid: List[RaidEntry] = []

    @property
    def raid(self) -> List[RaidEntry]:
        return list(self._raid)

    def log_raid(self, entry: RaidEntry) -> None:
        self._raid.append(entry)

    def run(self, ctx: DeptAgentContext, objective: str, impact_band: str = "medium") -> DeptAgentResult:  # pragma: no cover
        raise NotImplementedError
