# Data Science Project Template

A minimal, modern template for data science projects. This template provides the essential structure and tools to get started quickly, with a focus on reproducibility, modularity, and best practices.

## Project Structure

```
project-root/
├── conf/           # General configuration files (non-sensitive)
├── data/           # Data storage (raw, processed, etc.)
├── docker/         # Docker setup for reproducible environments
├── logs/           # Output logs (gitignored)
├── notebooks/      # Jupyter notebooks for exploration
├── src/            # Source code (scripts, modules)
├── .gitignore      # Ignore data, logs, etc.
├── .dockerignore   # Ignore files for Docker builds
├── docker-compose.yml
├── pyproject.toml  # Project dependencies and metadata
└── README.md       # Project overview and instructions
```

## Quickstart

### Recommended: Use Docker Compose for Development

For a fully reproducible environment, use the provided Docker Compose setup. This ensures you do not pollute your base Python environment and all dependencies are managed with [uv](https://github.com/astral-sh/uv).

#### 1. Build the dev image

```sh
docker-compose build dev
```

#### 2. Start the development environment

Recommended (with automatic port checking):
```sh
./scripts/start_dev.sh
```

Or directly:
```sh
docker-compose up dev
```

This will start a container with your code mounted, Jupyter Lab running on port 8888, and all dependencies installed via uv. You can run scripts, start Jupyter, or install new packages using uv inside the container shell.

##### Troubleshooting Port Conflicts

If you encounter `port is already allocated` errors:

```sh
# Check which ports are in use
./scripts/check_ports.sh

# Clean up conflicting ports
./scripts/cleanup_ports.sh
```

Alternatively, configure custom ports by copying `.env.example` to `.env` and modifying the port values. See [docs/DOCKER_SETUP.md](docs/DOCKER_SETUP.md) for detailed troubleshooting.

#### 3. Add or update dependencies (inside the container)

```sh
uv pip add <package>
uv pip remove <package>
```

#### 4. Run code (inside the container)

- Run scripts: `python src/main.py`
- Explore in notebooks: open files in `notebooks/` via Jupyter Lab (http://localhost:8888)

---

### Using Jupyter Notebooks in Your IDE (VS Code, Cursor, etc.)

You can work with notebooks inside the Docker container using your IDE's Jupyter extension (e.g., VS Code, Cursor).

#### 1. Start the dev container (if not already running)

```sh
docker-compose up dev
```

This will start Jupyter Lab inside the container, accessible at http://localhost:8888 (no token required).

#### 2. Open your project folder in your IDE

- Open the root of this project in VS Code, Cursor, or your preferred IDE.

#### 3. Connect to the running Jupyter server

- Open the Command Palette (e.g., `Cmd+Shift+P` in VS Code)
- Search for "Jupyter: Specify Jupyter server for connections"
- Enter the URL: `http://localhost:8888`
- Your IDE will now use the Jupyter server running in the Docker container for all notebooks.

#### 4. Open and run notebooks

- Open any `.ipynb` file in the `notebooks/` directory and run cells as usual. The code will execute inside the Docker container environment.

---

### Advanced/Manual Docker Usage (Alternative)

If you prefer not to use Docker Compose, you can build and run the Docker image manually:

```sh
docker build -f docker/Dockerfile -t ds-project .
docker run --rm -it -v $(pwd):/app ds-project
```

---

### (Alternative) Local Development (Not Recommended)

If you must run locally, ensure you use [uv](https://github.com/astral-sh/uv) and a virtual environment. Do **not** install packages globally or in your base Python environment.

```sh
pip install uv
uv pip install -r requirements.txt
```

---

## Best Practices
- Keep sensitive configs in `conf/local/` (gitignored)
- Do not commit data or notebook outputs
- Use Docker Compose for reproducible environments and uv for all Python package management

## About
This template is inspired by best practices in the data science community, but is intentionally minimal and tool-agnostic. Fork and adapt as needed