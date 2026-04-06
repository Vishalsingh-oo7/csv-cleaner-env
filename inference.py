import asyncio
import os
from typing import List
from openai import OpenAI

# ── Config ──────────────────────────────────────────
API_BASE_URL = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
API_KEY      = os.environ.get("HF_TOKEN", os.environ.get("OPENAI_API_KEY", ""))
MODEL_NAME   = os.environ.get("MODEL_NAME", "gpt-4o-mini")
IMAGE_NAME   = "csv-cleaner-env"
MAX_STEPS    = 5
MAX_TOTAL_REWARD = 1.0
SUCCESS_SCORE_THRESHOLD = 0.8

TASKS = ["easy", "medium", "hard"]

# ── Logging helpers (EXACT FORMAT REQUIRED) ──────────
def log_start(task: str, env: str, model: str):
    print(f"[START] task={task} env={env} model={model}", flush=True)

def log_step(step: int, action: str, reward: float, done: bool, error):
    print(
        f"[STEP] step={step} action={action[:80]!r} reward={reward:.4f} done={done} error={error}",
        flush=True,
    )

def log_end(success: bool, steps: int, score: float, rewards: List[float]):
    print(
        f"[END] success={success} steps={steps} score={score:.4f} rewards={rewards}",
        flush=True,
    )

# ── LLM call ─────────────────────────────────────────
def get_model_action(client: OpenAI, task_desc: str, dirty_csv: str, feedback: str, history: List[str]) -> str:
    history_text = "\n".join(history[-3:]) if history else "No previous attempts."
    prompt = f"""You are a data cleaning expert. Fix the CSV below according to the instructions.

TASK:
{task_desc}

DIRTY CSV:
{dirty_csv}

PREVIOUS FEEDBACK:
{feedback}

RECENT HISTORY:
{history_text}

Respond with ONLY the cleaned CSV text. No explanation, no markdown code blocks, just the raw CSV."""

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            max_tokens=1000,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content.strip()
    except Exception as exc:
        print(f"[DEBUG] Model request failed: {exc}", flush=True)
        return ""


async def run_task(env_url: str, task_id: str):
    from client import CSVCleanerEnv
    from models import CSVCleanAction

    client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

    history: List[str] = []
    rewards: List[float] = []
    steps_taken = 0
    score = 0.0
    success = False

    log_start(task=task_id, env="csv-cleaner-env", model=MODEL_NAME)

    async with CSVCleanerEnv(base_url=env_url) as env:
        result = await env.reset(task_id=task_id)
        obs = result.observation

        for step in range(1, MAX_STEPS + 1):
            if result.done:
                break

            cleaned_csv = get_model_action(
                client,
                obs.task_description,
                obs.dirty_csv,
                obs.feedback,
                history,
            )

            result = await env.step(CSVCleanAction(cleaned_csv=cleaned_csv, explanation=""))
            obs = result.observation

            reward = result.reward or 0.0
            done = result.done

            rewards.append(reward)
            steps_taken = step

            log_step(step=step, action=cleaned_csv, reward=reward, done=done, error=None)
            history.append(f"Step {step}: reward={reward:.2f} | feedback={obs.feedback}")

            if done:
                break

        score = max(rewards) if rewards else 0.0
        score = min(max(score, 0.0), 1.0)
        success = score >= SUCCESS_SCORE_THRESHOLD

    log_end(success=success, steps=steps_taken, score=score, rewards=rewards)
    return score


async def main():
    ENV_URL = os.environ.get("ENV_URL", "http://localhost:7860")
    all_scores = []
    for task_id in TASKS:
        score = await run_task(ENV_URL, task_id)
        all_scores.append(score)
        print(f"[DEBUG] Task {task_id} final score: {score:.4f}", flush=True)

    avg = sum(all_scores) / len(all_scores)
    print(f"[DEBUG] Average score across all tasks: {avg:.4f}", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
    