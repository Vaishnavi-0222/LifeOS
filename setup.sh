#!/bin/bash
# Setup LifeOS AI Project Structure

BASEPATH="c:\Users\vaish\Downloads\LifeOs_ai_agent"

# Create all directories
mkdir -p "$BASEPATH/backend/app/agents"
mkdir -p "$BASEPATH/backend/app/crews"
mkdir -p "$BASEPATH/backend/app/routes"
mkdir -p "$BASEPATH/backend/app/services"
mkdir -p "$BASEPATH/backend/app/models"
mkdir -p "$BASEPATH/backend/app/tools"

mkdir -p "$BASEPATH/frontend/src/components"
mkdir -p "$BASEPATH/frontend/src/pages"
mkdir -p "$BASEPATH/frontend/src/store"
mkdir -p "$BASEPATH/frontend/src/services"
mkdir -p "$BASEPATH/frontend/src/composables"
mkdir -p "$BASEPATH/frontend/src/assets"
mkdir -p "$BASEPATH/frontend/src/utils"

echo "✓ Project structure created successfully"
