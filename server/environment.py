import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import CSVCleanAction, CSVCleanObservation, CSVCleanState
from tasks import TASKS
from openenv.core.env_server import Environment


class CSVCleanerEnvironment(Environment):

    def __init__(self):
        self.task_id = "easy"
        self.current_step = 0
        self.max_steps = 5
        self.best_score = 0.0
        self.last_feedback = ""
        self.task = TASKS["easy"]

    def reset(self, task_id: str = "easy") -> CSVCleanObservation:
        self.task_id = task_id if task_id in TASKS else "easy"
        self.task = TASKS[self.task_id]
        self.current_step = 0
        self.max_steps = self.task["max_steps"]
        self.best_score = 0.0
        self.last_feedback = "New episode started. Fix the CSV below."

        return CSVCleanObservation(
            dirty_csv=self.task["dirty_csv"],
            task_description=self.task["description"],
            feedback=self.last_feedback,
            issues_remaining=-1,
            step_count=0,
            done=False,
            reward=0.0,
        )

    def step(self, action: CSVCleanAction) -> CSVCleanObservation:
        self.current_step += 1

        score, feedback = self.task["grader"](action.cleaned_csv)

        if score > self.best_score:
            self.best_score = score

        done = (score >= 1.0) or (self.current_step >= self.max_steps)
        self.last_feedback = feedback

        return CSVCleanObservation(
            dirty_csv=self.task["dirty_csv"],
            task_description=self.task["description"],
            feedback=feedback,
            issues_remaining=0 if score >= 1.0 else -1,
            step_count=self.current_step,
            done=done,
            reward=score,
        )

    def state(self) -> CSVCleanState:
        return CSVCleanState(
            task_id=self.task_id,
            current_step=self.current_step,
            max_steps=self.max_steps,
            best_score=self.best_score,
        )
    