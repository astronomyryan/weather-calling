#!/usr/bin/env bash

# Run the API server
uvicorn app.main:app --reload --port 8000

# In another terminal, run the poller:
# python worker/poller.py
