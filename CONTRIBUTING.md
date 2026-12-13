# Contributing

1. Create and activate a Python virtual environment.
2. Install development dependencies with `pip install -r requirements-dev.txt`.
3. Copy `.env.example` to `.env` and configure a private random secret.
4. Run `python -m pytest` before submitting changes.
5. Keep changes focused and document behavior or configuration changes.

Add tests for changed behavior. Do not commit `.env`, secrets, SQLite databases, virtual environments, caches, or generated files. Keep the Router → Service → Repository → Database separation unless a change has a clear benefit. Contributions are provided under the project's MIT license.
