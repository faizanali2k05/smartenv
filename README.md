# smartenv

Simple environment variable management for Python applications.

## Features

- Automatically load values from a `.env` file
- Validate required environment variables
- Support default values
- Return typed values for `int`, `bool`, and `list`
- Raise clear, colorful errors

## Quick start

```python
from smartenv import Env

env = Env()

DATABASE_URL = env.require("DATABASE_URL")
DEBUG = env.bool("DEBUG", default=False)
PORT = env.int("PORT", default=8000)
```

## Installation

```bash
pip install smartenv-py
```
