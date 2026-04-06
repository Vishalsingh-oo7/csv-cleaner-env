# 🧹 CSV Cleaner Environment

> ## OpenEnv Hackathon 2026 — Meta & Hugging Face

---
title: CSV Cleaner Env
emoji: 🧹
colorFrom: blue
colorTo: green
sdk: docker
pinned: false
tags:
  - openenv
---

## CSV Cleaner Environment that An OpenEnv environment where an AI agent fixes messy CSV files.


## Usage
```python
from client import CSVCleanerEnv
from models import CSVCleanAction

async with CSVCleanerEnv(base_url="https://vishalsinghoo7-csv-cleaner-env.hf.space") as env:
    result = await env.reset(task_id="easy")
    print(result.observation.dirty_csv)
```

## API Endpoints
- `GET /health` — Health check
- `POST /reset` — Start new episode
- `POST /step` — Submit cleaned CSV
- `GET /state` — Get current state
---

## ✅ What I Built

| Component | Description | Status |
|-----------|-------------|--------|
| 🎯 **3 Tasks** | Easy, Medium, Hard CSV cleaning challenges | ✅ Done |
| 🤖 **AI Graders** | Programmatic scoring 0.0 → 1.0 per task | ✅ Done |
| 🔁 **OpenEnv API** | Full reset/step/state spec compliance | ✅ Done |
| 📦 **Pydantic Models** | Typed Action, Observation, State models | ✅ Done |
| 🐳 **Docker** | Containerized, builds and runs cleanly | ✅ Done |
| 🤗 **HF Space** | Deployed and live on Hugging Face | ✅ Done |
| ✅ **Validation** | 6/6 OpenEnv checks passed | ✅ Done |
| 🧠 **Inference Script** | Baseline LLM agent via OpenAI client | ✅ Done |
| 🌐 **Homepage** | Professional API homepage | ✅ Done |

---

## 👨‍💻 About the Creator

| | |
|---|---|
| **Name** | Vishal Singh |
| **Email** | vishalsingh.datasc@gmail.com |
| **Hackathon** | OpenEnv Hackathon 2026 |
| **Track** | Solo Warrior |
| **Domain** | Data Cleaning / CSV Repair |
