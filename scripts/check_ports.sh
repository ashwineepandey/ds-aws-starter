#!/bin/bash
# Script to check and optionally free up ports used by docker-compose

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Ports to check (from docker-compose.yml)
PORTS=(8888 8000 8001)

echo "Checking port availability..."
echo

CONFLICTS=0

for PORT in "${PORTS[@]}"; do
    if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$PORT -sTCP:LISTEN -t)
        PROCESS=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        echo -e "${RED}✗${NC} Port $PORT is in use by process $PROCESS (PID: $PID)"
        CONFLICTS=$((CONFLICTS + 1))
    else
        echo -e "${GREEN}✓${NC} Port $PORT is available"
    fi
done

echo

if [ $CONFLICTS -gt 0 ]; then
    echo -e "${YELLOW}Found $CONFLICTS port conflict(s)${NC}"
    echo
    echo "Options:"
    echo "  1. Stop conflicting processes manually"
    echo "  2. Run './scripts/cleanup_ports.sh' to kill processes using these ports"
    echo "  3. Modify docker-compose.yml to use different ports"
    exit 1
else
    echo -e "${GREEN}All ports are available!${NC}"
    exit 0
fi
