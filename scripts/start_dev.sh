#!/bin/bash
# Wrapper script to start docker-compose with automatic port checking

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo "Starting data science development environment..."
echo

# Check if .env exists, if not suggest creating it
if [ ! -f .env ]; then
    echo -e "${YELLOW}Note: No .env file found. Using default ports.${NC}"
    echo "To customize ports, copy .env.example to .env and modify:"
    echo "  cp .env.example .env"
    echo
fi

# Run port check
echo "Checking port availability..."
if ./scripts/check_ports.sh; then
    echo
    echo -e "${GREEN}All ports available. Starting docker-compose...${NC}"
    echo
    docker-compose up dev
else
    echo
    echo -e "${RED}Port conflicts detected!${NC}"
    echo
    read -p "Would you like to clean up conflicting ports? (y/n) " -n 1 -r
    echo
    
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        ./scripts/cleanup_ports.sh
        echo
        echo -e "${GREEN}Starting docker-compose...${NC}"
        echo
        docker-compose up dev
    else
        echo
        echo "Aborted. Please resolve port conflicts manually or use custom ports."
        echo "See docs/DOCKER_SETUP.md for details."
        exit 1
    fi
fi
