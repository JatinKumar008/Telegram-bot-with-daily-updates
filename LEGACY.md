# Legacy folder (`venv1`)

This directory was mistakenly used as a **git repository** with a Python virtualenv (`Lib/`, `Scripts/`) committed to git.

**Active development moved to:** [`../standalone/`](../standalone/)

## What to do

1. Use `standalone/` for all new work (see its `README.md`).
2. Create a fresh venv inside `standalone/`, not here.
3. You can delete this entire `venv1/` folder once you have copied `.env` to `standalone/.env`.
4. If any Telegram bot token was ever committed in `mainfile.py`, revoke it in [@BotFather](https://t.me/BotFather).

## Full platform

For the API, database, worker, and web dashboard, use [`../backend/`](../backend/) and the root [`../README.md`](../README.md).
