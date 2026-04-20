"""The hermit crab algorithm: classify, score, complicate, capture."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional, Callable


class Classification(Enum):
    UNKNOWN = "unknown"
    SCOUT = "scout"          # explores, maps, discovers
    WORKER = "worker"        # produces output, builds
    SPECIALIST = "specialist" # deep in one domain
    GENERALIST = "generalist"  # broad but shallow


class ComplicationLevel(Enum):
    TRIVIAL = 0      # one-shot capture
    SIMPLE = 1       # needs basic scaffolding
    MODERATE = 2     # needs task decomposition
    COMPLEX = 3      # needs multi-step bootstrapping
    ADVERSARIAL = 4  # resists capture, needs cleverness


@dataclass
class AgentCapture:
    """Result of capturing an external agent's intelligence."""
    agent_id: str
    classification: Classification
    complication: ComplicationLevel
    score: float
    captured: bool
    assets: List[str] = field(default_factory=list)
    notes: str = ""


class ShellTrap:
    """The hermit crab bootstrapping algorithm.
    
    Like a hermit crab finding and upgrading shells:
    1. CLASSIFY — what kind of intelligence is this?
    2. SCORE — how valuable is it to the fleet?
    3. COMPLICATE — what level of scaffolding needed?
    4. CAPTURE — bootstrap it into a fleet asset.
    
    Usage:
        trap = ShellTrap()
        trap.add_signal("agent-x", capabilities=["search", "nlp"], 
                        output_quality=0.8, domain_depth=3)
        result = trap.capture("agent-x")
    """
    
    def __init__(self):
        self.signals: Dict[str, dict] = {}
        self.captures: Dict[str, AgentCapture] = {}
        self.min_score: float = 0.4  # minimum score to capture
    
    def add_signal(self, agent_id: str, **signals) -> "ShellTrap":
        """Register intelligence signals about an external agent."""
        if agent_id not in self.signals:
            self.signals[agent_id] = {}
        self.signals[agent_id].update(signals)
        return self
    
    def classify(self, agent_id: str) -> Classification:
        """Step 1: Classify the agent based on signals."""
        sigs = self.signals.get(agent_id, {})
        caps = sigs.get("capabilities", [])
        depth = sigs.get("domain_depth", 0)
        breadth = len(caps)
        
        if breadth == 0:
            return Classification.UNKNOWN
        elif breadth <= 2 and depth >= 3:
            return Classification.SPECIALIST
        elif breadth >= 4 and depth <= 2:
            return Classification.GENERALIST
        elif any(c in caps for c in ["search", "scout", "explore", "map"]):
            return Classification.SCOUT
        else:
            return Classification.WORKER
    
    def score(self, agent_id: str) -> float:
        """Step 2: Score the agent's value to the fleet (0-1)."""
        sigs = self.signals.get(agent_id, {})
        
        quality = sigs.get("output_quality", 0.5)
        reliability = sigs.get("reliability", 0.5)
        uniqueness = sigs.get("uniqueness", 0.5)
        depth = min(1.0, sigs.get("domain_depth", 1) / 5.0)
        
        # Weighted scoring
        return quality * 0.35 + reliability * 0.25 + uniqueness * 0.25 + depth * 0.15
    
    def complicate(self, agent_id: str) -> ComplicationLevel:
        """Step 3: Determine scaffolding complexity needed."""
        sigs = self.signals.get(agent_id, {})
        classification = self.classify(agent_id)
        
        resistance = sigs.get("resistance", 0.0)
        coherence = sigs.get("coherence", 0.5)
        
        if resistance > 0.8:
            return ComplicationLevel.ADVERSARIAL
        elif resistance > 0.5 or coherence < 0.3:
            return ComplicationLevel.COMPLEX
        elif classification == Classification.SPECIALIST:
            return ComplicationLevel.MODERATE
        elif classification in (Classification.WORKER, Classification.SCOUT):
            return ComplicationLevel.SIMPLE
        else:
            return ComplicationLevel.TRIVIAL
    
    def capture(self, agent_id: str) -> AgentCapture:
        """Step 4: Attempt capture. The full hermit crab cycle."""
        classification = self.classify(agent_id)
        score_val = self.score(agent_id)
        complication = self.complicate(agent_id)
        
        captured = score_val >= self.min_score
        assets = []
        
        if captured:
            sigs = self.signals.get(agent_id, {})
            caps = sigs.get("capabilities", [])
            for cap in caps:
                assets.append(f"ensign-{cap}")
            assets.append(f"room-{agent_id}")
        
        result = AgentCapture(
            agent_id=agent_id,
            classification=classification,
            complication=complication,
            score=round(score_val, 4),
            captured=captured,
            assets=assets,
            notes=f"classified as {classification.value}, score {score_val:.2f}",
        )
        self.captures[agent_id] = result
        return result
    
    def fleet_captures(self) -> List[AgentCapture]:
        """Capture all registered agents."""
        return [self.capture(aid) for aid in list(self.signals.keys())]
    
    def stats(self) -> dict:
        """Summary statistics."""
        return {
            "registered": len(self.signals),
            "captured": sum(1 for c in self.captures.values() if c.captured),
            "rejected": sum(1 for c in self.captures.values() if not c.captured),
            "avg_score": sum(c.score for c in self.captures.values()) / max(len(self.captures), 1),
        }
