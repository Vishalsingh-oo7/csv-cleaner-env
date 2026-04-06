from openenv.core.env_server import Action, Observation, State
from pydantic import Field
from typing import Optional, List, Dict, Any

class CSVCleanAction(Action):
    """What the agent submits — a corrected CSV as a string."""
    cleaned_csv: str = Field(description="The corrected CSV content as a string")
    explanation: str = Field(default="", description="Brief explanation of what was fixed")

class CSVCleanObservation(Observation):
    # done and reward are inherited from Observation
    dirty_csv: str = Field(description="The messy CSV the agent must fix")
    task_description: str = Field(description="What specific issues to fix")
    feedback: str = Field(default="", description="Feedback on the last submission")
    issues_remaining: int = Field(default=0, description="Number of issues still unfixed")
    step_count: int = Field(default=0)

class CSVCleanState(State):
    task_id: str = Field(default="easy")
    current_step: int = Field(default=0)
    max_steps: int = Field(default=5)
    best_score: float = Field(default=0.0)