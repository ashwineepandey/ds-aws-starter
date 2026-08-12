#!/bin/bash
# Script to clean up ports used by docker-compose

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Ports to clean up (from docker-compose.yml)
PORTS=(8888 8000 8001)

echo -e "${YELLOW}WARNING: This will kill processes using ports ${PORTS[*]}${NC}"
echo
read -p "Continue? (y/n) " -n 1 -r
echo

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Aborted."
    exit 0
fi

echo
echo "Cleaning up ports..."
echo

for PORT in "${PORTS[@]}"; do
    if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null 2>&1; then
        PID=$(lsof -Pi :$PORT -sTCP:LISTEN -t)
        PROCESS=$(ps -p $PID -o comm= 2>/dev/null || echo "unknown")
        echo -e "Killing process $PROCESS (PID: $PID) on port $PORT..."
        kill -9 $PID 2>/dev/null || echo -e "${RED}Failed to kill PID $PID${NC}"
    else
        echo -e "${GREEN}✓${NC} Port $PORT already free"
    fi
done

echo
echo -e "${GREEN}Port cleanup complete!${NC}"
echo "You can now run 'docker-compose up dev'"
