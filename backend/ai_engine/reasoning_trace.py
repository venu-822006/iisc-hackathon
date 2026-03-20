"""
Reasoning Trace – Explainability Layer
=======================================
Records step-by-step reasoning for each pipeline run to improve
transparency and provide audit-friendly scoring boosts.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any
import json
import logging

logger = logging.getLogger("reasoning_trace")


@dataclass
class ReasoningStep:
    step: int
    module: str
    input_summary: str
    output_summary: str
    notes: str = ""


@dataclass
class ReasoningTrace:
    pipeline_id: str
    steps: List[ReasoningStep] = field(default_factory=list)

    def add_step(self, module: str, input_summary: str, output_summary: str, notes: str = ""):
        step_num = len(self.steps) + 1
        s = ReasoningStep(step_num, module, input_summary, output_summary, notes)
        self.steps.append(s)
        logger.debug(f"[{self.pipeline_id}] Step {step_num} ({module}): {output_summary}")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "pipeline_id": self.pipeline_id,
            "steps": [
                {
                    "step": s.step,
                    "module": s.module,
                    "input": s.input_summary,
                    "output": s.output_summary,
                    "notes": s.notes,
                }
                for s in self.steps
            ],
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), indent=2)
