"""
social-proof - Collect testimonials and reviews
"""
import time
import logging
from typing import Dict, List, Optional
from dataclasses import dataclass, field

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

@dataclass
class Task:
    task_id: str
    action: str
    target: str
    params: Dict = field(default_factory=dict)
    status: str = "pending"
    result: Optional[str] = None

class SocialProof:
    def __init__(self, max_retries: int = 3, delay: float = 1.0):
        self.max_retries = max_retries
        self.delay = delay
        self.queue: List[Task] = []
        self.results: List[Task] = []

    def add_task(self, action: str, target: str, **params) -> str:
        task_id = f"task-{len(self.queue) + len(self.results) + 1}"
        task = Task(task_id=task_id, action=action, target=target, params=params)
        self.queue.append(task)
        log.info(f"Added task {task_id}: {action} on {target}")
        return task_id

    def execute(self, task: Task) -> Optional[str]:
        log.info(f"Executing {task.task_id}: {task.action}")
        try:
            result = "Completed: testimonial collected"
            task.status = "done"
            task.result = result
            return result
        except Exception as e:
            task.status = "failed"
            log.error(f"Failed {task.task_id}: {e}")
            return None

    def run_all(self):
        while self.queue:
            task = self.queue.pop(0)
            for attempt in range(self.max_retries):
                result = self.execute(task)
                if result:
                    self.results.append(task)
                    break
                log.warning(f"Retry {attempt + 1}/{self.max_retries} for {task.task_id}")
                time.sleep(self.delay * (attempt + 1))

    def summary(self):
        done = sum(1 for t in self.results if t.status == "done")
        failed = sum(1 for t in self.results if t.status == "failed")
        print(f"Done: {done}, Failed: {failed}, Total: {len(self.results)}")

if __name__ == "__main__":
    bot = SocialProof()
    bot.add_task("process", "example_target")
    bot.run_all()
    bot.summary()
