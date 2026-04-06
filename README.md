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

# CSV Cleaner Environment

An OpenEnv environment where an AI agent fixes messy CSV files.

## Tasks
- **Easy**: Fix missing values in employee dataset
- **Medium**: Fix duplicates, type errors, formatting in product dataset  
- **Hard**: Full multi-issue transaction dataset cleaning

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