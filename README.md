# Starlette + HTMX + TypeScript

This project is a template for building web applications using Starlette, HTMX, and TypeScript.

## Setup

1.  **Install Python dependencies:**
    ```bash
    uv sync
    ```

2.  **Install JavaScript dependencies:**
    ```bash
    pnpm install
    ```

## Execution Modes

This project has three execution modes defined in `pyproject.toml` and managed by `uv`.

1.  **`compile`**: Compiles the TypeScript code into JavaScript.
    ```bash
    uv run poe build
    ```

2.  **`run`**: Runs the Starlette application in production mode.
    ```bash
    uv run poe serve
    ```

3.  **`dev`**: Starts the development server. This will:
    *   Run the Starlette application with live-reload.
    *   Watch for changes in TypeScript files and recompile them.
    *   The browser will automatically reload when changes are detected.

    ```bash
    uv run poe dev
    ```
