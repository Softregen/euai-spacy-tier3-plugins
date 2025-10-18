#!/bin/bash
# GPL-3.0 Licensed spaCy Tier 3 Models Installer
# This script installs French, Polish, and Spanish spaCy models to /var/lib/euai/spacy_plugins/
#
# Authors: Yuriy & Marina Paramonov
# Date: 2025-10-13
# Copyright (c) 2025 Softregen LLC. All rights reserved.

PLUGIN_DIR="/var/lib/euai/spacy_plugins"
AGREEMENT_FILE="$PLUGIN_DIR/GPL_AGREEMENT_ACCEPTED"

echo "================================================================================"
echo "IMPORTANT: GPL-3.0 LICENSE NOTICE"
echo "================================================================================"
echo ""
echo "You are about to install spaCy models licensed under GPL-3.0."
echo ""
echo "These licenses require that:"
echo "1. GPL-3.0: If you distribute software using these models, your"
echo "   software must also be licensed under GPL-3.0 (copyleft)."
echo ""
echo "Models to be installed:"
echo "  - FR: fr_core_news_sm (GPL-3.0)"
echo "  - PL: pl_core_news_sm (GPL-3.0)"
echo "  - ES: es_core_news_sm (GPL-3.0)"
echo ""
echo "By proceeding, you acknowledge that you understand these license"
echo "requirements and agree to comply with them."
echo "================================================================================"
echo ""

read -p "Do you agree to the GPL-3.0 license terms? (yes/no): " consent

if [[ ! "$consent" =~ ^(yes|y|YES|Y)$ ]]; then
    echo ""
    echo "❌ Installation cancelled. User did not agree to license terms."
    exit 0
fi

echo ""
echo "✅ User agreed to GPL-3.0 license terms."
echo ""

# Create plugin directory if it doesn't exist
if [ ! -d "$PLUGIN_DIR" ]; then
    echo "Creating plugin directory: $PLUGIN_DIR"
    sudo mkdir -p "$PLUGIN_DIR"
    sudo chmod 755 "$PLUGIN_DIR"
fi

# Install models to custom location
echo "Installing models to: $PLUGIN_DIR"
echo ""

for model in fr_core_news_sm pl_core_news_sm es_core_news_sm; do
    echo "📦 Installing $model..."
    uv run python -m spacy download $model

    # Link model to plugin directory
    MODEL_PATH=$(uv run python -c "import $model; print($model.__path__[0])")
    sudo ln -sf "$MODEL_PATH" "$PLUGIN_DIR/$model"

    echo "✅ $model installed and linked to plugin directory"
    echo ""
done

# Create GPL agreement file
echo "Creating GPL agreement marker file..."
sudo touch "$AGREEMENT_FILE"
sudo chmod 644 "$AGREEMENT_FILE"
echo "User accepted GPL-3.0 license on $(date)" | sudo tee "$AGREEMENT_FILE" > /dev/null

echo ""
echo "================================================================================"
echo "✅ Tier 3 GPL models installation complete!"
echo ""
echo "To enable Tier 3 models in your application, set:"
echo "  export SPACY_ENABLE_TIER3_PLUGINS=true"
echo ""
echo "Or in your .env file:"
echo "  SPACY_ENABLE_TIER3_PLUGINS=true"
echo "================================================================================"
