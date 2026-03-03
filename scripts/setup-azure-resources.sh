#!/bin/bash
# =============================================================================
# AI-102 Study Environment Setup Script
# Sets up Azure resources needed for hands-on labs
# =============================================================================

set -e  # Exit on error

# ─── Configuration ─────────────────────────────────────────────────────────
RESOURCE_GROUP="ai102-study-rg"
LOCATION="eastus"
AI_SERVICES_NAME="ai102-multiservice-$(date +%s)"
SEARCH_SERVICE_NAME="ai102-search-$(date +%s)"
STORAGE_ACCOUNT="ai102storage$(date +%s | tail -c 8)"
OPENAI_NAME="ai102-openai-$(date +%s)"

echo "============================================="
echo "AI-102 Study Environment Setup"
echo "Location: $LOCATION"
echo "Resource Group: $RESOURCE_GROUP"
echo "============================================="

# ─── Prerequisites Check ───────────────────────────────────────────────────
if ! command -v az &> /dev/null; then
    echo "❌ Azure CLI not found. Install from https://aka.ms/installazurecli"
    exit 1
fi

echo "✅ Azure CLI found: $(az version --output tsv --query '\"azure-cli\"')"

# Check login status
if ! az account show &> /dev/null; then
    echo "Please login to Azure..."
    az login
fi

SUBSCRIPTION=$(az account show --query name --output tsv)
echo "✅ Logged in to subscription: $SUBSCRIPTION"

# ─── Resource Group ─────────────────────────────────────────────────────────
echo ""
echo "Creating resource group: $RESOURCE_GROUP..."
az group create \
    --name "$RESOURCE_GROUP" \
    --location "$LOCATION" \
    --output none

echo "✅ Resource group created"

# ─── Azure AI Services (Multi-service) ──────────────────────────────────────
echo ""
echo "Creating Azure AI Services multi-service resource..."
echo "(This covers: Language, Vision, Speech, Translator, Document Intelligence)"

az cognitiveservices account create \
    --name "$AI_SERVICES_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --kind CognitiveServices \
    --sku S0 \
    --location "$LOCATION" \
    --yes \
    --output none

AI_ENDPOINT=$(az cognitiveservices account show \
    --name "$AI_SERVICES_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --query "properties.endpoint" \
    --output tsv)

AI_KEY=$(az cognitiveservices account keys list \
    --name "$AI_SERVICES_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --query "key1" \
    --output tsv)

echo "✅ Azure AI Services created"
echo "   Endpoint: $AI_ENDPOINT"

# ─── Azure AI Search ─────────────────────────────────────────────────────────
echo ""
echo "Creating Azure AI Search service..."

az search service create \
    --name "$SEARCH_SERVICE_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --sku Free \
    --location "$LOCATION" \
    --output none

SEARCH_ENDPOINT="https://${SEARCH_SERVICE_NAME}.search.windows.net"
SEARCH_KEY=$(az search admin-key show \
    --service-name "$SEARCH_SERVICE_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --query "primaryKey" \
    --output tsv)

echo "✅ Azure AI Search created (Free tier — for labs only)"
echo "   Endpoint: $SEARCH_ENDPOINT"

# ─── Storage Account (for Document Intelligence labs) ────────────────────────
echo ""
echo "Creating Storage Account for document labs..."

az storage account create \
    --name "$STORAGE_ACCOUNT" \
    --resource-group "$RESOURCE_GROUP" \
    --sku Standard_LRS \
    --location "$LOCATION" \
    --output none

STORAGE_CONNECTION=$(az storage account show-connection-string \
    --name "$STORAGE_ACCOUNT" \
    --resource-group "$RESOURCE_GROUP" \
    --query connectionString \
    --output tsv)

echo "✅ Storage account created: $STORAGE_ACCOUNT"

# ─── Enable Diagnostic Logging ───────────────────────────────────────────────
echo ""
echo "Enabling diagnostic logging for AI Services..."

# Create Log Analytics workspace
LOG_WORKSPACE="ai102-logs-$(date +%s | tail -c 6)"
az monitor log-analytics workspace create \
    --resource-group "$RESOURCE_GROUP" \
    --workspace-name "$LOG_WORKSPACE" \
    --location "$LOCATION" \
    --output none

LOG_WORKSPACE_ID=$(az monitor log-analytics workspace show \
    --resource-group "$RESOURCE_GROUP" \
    --workspace-name "$LOG_WORKSPACE" \
    --query id \
    --output tsv)

AI_RESOURCE_ID=$(az cognitiveservices account show \
    --name "$AI_SERVICES_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --query id \
    --output tsv)

az monitor diagnostic-settings create \
    --name "ai102-diagnostics" \
    --resource "$AI_RESOURCE_ID" \
    --workspace "$LOG_WORKSPACE_ID" \
    --logs '[{"category": "Audit", "enabled": true}, {"category": "RequestResponse", "enabled": true}]' \
    --metrics '[{"category": "AllMetrics", "enabled": true}]' \
    --output none

echo "✅ Diagnostic logging enabled → Log Analytics: $LOG_WORKSPACE"

# ─── Save Environment Variables ──────────────────────────────────────────────
echo ""
echo "Saving environment variables to .env file..."

cat > .env << EOF
# AI-102 Study Environment Variables
# Generated: $(date)
# IMPORTANT: Add .env to .gitignore — never commit secrets

# Azure AI Services
LANGUAGE_ENDPOINT=$AI_ENDPOINT
VISION_ENDPOINT=$AI_ENDPOINT
SPEECH_REGION=$LOCATION
DOCUMENT_INTELLIGENCE_ENDPOINT=$AI_ENDPOINT
AI_SERVICES_KEY=$AI_KEY

# Azure AI Search
AZURE_SEARCH_ENDPOINT=$SEARCH_ENDPOINT
AZURE_SEARCH_KEY=$SEARCH_KEY
AZURE_SEARCH_INDEX=ai102-index

# Storage
AZURE_STORAGE_CONNECTION_STRING=$STORAGE_CONNECTION

# Resource Group (for cleanup)
RESOURCE_GROUP=$RESOURCE_GROUP
EOF

echo "✅ Environment variables saved to .env"
echo "⚠️  Make sure .env is in your .gitignore!"

# ─── Summary ─────────────────────────────────────────────────────────────────
echo ""
echo "============================================="
echo "✅ AI-102 Study Environment Ready!"
echo "============================================="
echo ""
echo "Resources created in: $RESOURCE_GROUP"
echo ""
echo "Next steps:"
echo "  1. Run: source .env  (or set variables in your IDE)"
echo "  2. For Azure OpenAI: request access via Azure portal"
echo "  3. Start with: demos/01-plan-manage/demo_plan_manage.py"
echo ""
echo "To clean up all resources (avoid charges):"
echo "  az group delete --name $RESOURCE_GROUP --yes --no-wait"
echo ""
echo "Estimated cost: ~\$0-5/month on Free/S0 tiers with light usage"
echo "============================================="
