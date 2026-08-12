# Docker Setup and Troubleshooting

## Quick Start

Start the development environment:
```bash
docker-compose up dev
```

Access Jupyter Lab at http://localhost:8888

## Port Conflicts

### Problem
Error: `Bind for *******:8000 failed: port is already allocated`

This occurs when another process is using ports 8888 (Jupyter), 8000 (FastAPI), or 8001 (API server).

### Solutions

#### Option 1: Check and Clean Up Ports (Recommended)

Check which ports are in use:
```bash
./scripts/check_ports.sh
```

Clean up conflicting ports:
```bash
./scripts/cleanup_ports.sh
```

#### Option 2: Use Different Ports

Create a `.env` file to override default ports:
```bash
cp .env.example .env
```

Edit `.env` and change ports:
```bash
JUPYTER_PORT=8889
API_PORT=8002
API_SERVER_PORT=8003
```

Then start docker-compose:
```bash
docker-compose up dev
```

Access Jupyter at http://localhost:8889 (or your configured port)

#### Option 3: Find and Kill Process Manually

Find process using port 8000:
```bash
lsof -i :8000
```

Kill the process:
```bash
kill -9 <PID>
```

## Common Issues

### Container Already Running

If you see container name conflicts:
```bash
docker-compose down
docker-compose up dev
```

### Port Still In Use After Cleanup

Check for docker containers still running:
```bash
docker ps -a
```

Stop all containers:
```bash
docker-compose down
docker stop $(docker ps -aq)
```

### Changes Not Reflecting

Rebuild the container:
```bash
docker-compose build dev
docker-compose up dev
```

## Services

### dev
Development environment with Jupyter Lab
- Default port: 8888
- Includes all project dependencies
- Hot-reloads code changes

### api
FastAPI server for model serving
- Default port: 8001
- Run with: `docker-compose up api`

## Configuration

### Default Ports
- Jupyter Lab: 8888
- FastAPI (dev): 8000
- FastAPI (api): 8001

### Environment Variables

All ports are configurable via `.env` file:
- `JUPYTER_PORT`: Jupyter Lab external port
- `API_PORT`: FastAPI dev service external port
- `API_SERVER_PORT`: FastAPI api service external port

### Volume Mounts
- `./:/app` - Project directory mounted to /app
- `~/.ssh:/root/.ssh:ro` - SSH keys for GitHub access (read-only)

## Best Practices

1. Always check port availability before starting: `./scripts/check_ports.sh`
2. Use `.env` file for personal port configurations
3. Run `docker-compose down` when finished to free up resources
4. Commit `.env.example` but never commit `.env` (contains personal config)

## Development Workflow

Start development:
```bash
# Check ports
./scripts/check_ports.sh

# Start container
docker-compose up dev

# Access Jupyter at http://localhost:8888
```

Stop development:
```bash
# Ctrl+C to stop, then:
docker-compose down
```

Rebuild after dependency changes:
```bash
docker-compose build dev
docker-compose up dev
```
