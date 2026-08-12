# Helper Scripts

Utility scripts for common development tasks.

## Available Scripts

### start_dev.sh
Start the development environment with automatic port conflict detection and resolution.

```bash
./scripts/start_dev.sh
```

This script will:
1. Check if ports 8888, 8000, and 8001 are available
2. Offer to clean up conflicting ports if conflicts are detected
3. Start docker-compose dev service

### check_ports.sh
Check if required ports are available.

```bash
./scripts/check_ports.sh
```

Checks ports 8888 (Jupyter), 8000 (FastAPI dev), and 8001 (FastAPI api) and reports which are in use.

Exit code: 0 if all ports available, 1 if conflicts exist.

### cleanup_ports.sh
Clean up processes using required ports.

```bash
./scripts/cleanup_ports.sh
```

Prompts for confirmation before killing processes using ports 8888, 8000, and 8001.

Use with caution: this will terminate any processes using these ports.

## Usage Examples

Start development environment:
```bash
./scripts/start_dev.sh
```

Check ports before manual docker-compose:
```bash
./scripts/check_ports.sh && docker-compose up dev
```

Force cleanup and restart:
```bash
./scripts/cleanup_ports.sh
docker-compose up dev
```

## Configuration

Port numbers are defined in each script and match docker-compose.yml defaults. To use different ports permanently, create a .env file:

```bash
cp .env.example .env
# Edit .env to set custom ports
```
