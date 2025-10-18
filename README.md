# EU AI Act - spaCy Tier 3 GPL Language Models Plugin

**LICENSE: GPL-3.0** (This plugin only - the main EU AI Act compliance system is MIT-licensed)

## Overview

This is a **separate GPL-licensed plugin repository** for the [EU AI Act Compliance System](https://github.com/softregen/eu-ai-act-compliance). It provides spaCy language model support for French, Polish, and Spanish using GPL-3.0 licensed models.

**Why Separate?** To maintain license isolation. The main compliance system is MIT-licensed for commercial flexibility, while this plugin contains GPL-licensed spaCy models that require copyleft compliance.

## ⚠️ Important License Notice

- **This plugin**: GPL-3.0 licensed (spaCy models)
- **Main system**: MIT-licensed (commercial-friendly)
- **Installation**: Optional - only install if you need these specific languages
- **Compliance**: By installing this plugin, you agree to GPL-3.0 terms (see LICENSE file)

## Supported Languages

- **French (fr)**: `fr_core_news_sm` - GPL-3.0
- **Polish (pl)**: `pl_core_news_sm` - GPL-3.0
- **Spanish (es)**: `es_core_news_sm` - GPL-3.0

These models enable Named Entity Recognition (NER) and linguistic analysis for multilingual EU AI Act document processing.

## Installation

### Prerequisites

- Python 3.10+
- spaCy 3.x
- Main EU AI Act Compliance System installed

### Install Plugin

```bash
# Clone this repository
git clone https://github.com/softregen/euai-spacy-tier3-plugins.git
cd euai-spacy-tier3-plugins

# Run installer (requires consent)
./install.sh
```

The installer will:
1. Display GPL-3.0 license terms
2. Request your explicit consent
3. Install models to `/var/lib/euai/spacy_plugins/`
4. Create GPL agreement marker file

### Manual Installation

```bash
# Install using Python script
python install_spacy_tier3_models.py --install-dir /var/lib/euai/spacy_plugins
```

## Enabling in Application

After installation, enable in your `.env` file:

```bash
SPACY_ENABLE_TIER3_PLUGINS=true
SPACY_PLUGIN_DIR=/var/lib/euai/spacy_plugins
```

Then restart your EU AI Act Compliance System.

## License Compliance

By installing this plugin, you agree that:

- These models are licensed under **GPL-3.0**
- If you distribute software using these models, your software must also be GPL-3.0 licensed (copyleft requirement)
- Commercial use is allowed but GPL terms still apply
- You must provide source code to users of your distributed software

**Important**: The main EU AI Act Compliance System remains MIT-licensed. This plugin is optional and only required for French/Polish/Spanish language support.

## Alternative: Use Tier 1/2 Languages

If GPL licensing is incompatible with your use case, consider using the **24 Tier 1 and Tier 2 languages** available in the main system, which use MIT/Apache-licensed models:

**Tier 1 (Universal NER)**: English, German, Italian, Dutch, Portuguese, Romanian, Greek, Bulgarian, Danish, Finnish, Swedish

**Tier 2 (Custom Training)**: Croatian, Czech, Estonian, Hungarian, Irish, Latvian, Lithuanian, Maltese, Slovak, Slovenian, Spanish (non-GPL alternative available)

See main repository documentation for details.

## Technical Details

### Installation Directory

- **Default**: `/var/lib/euai/spacy_plugins/`
- **Structure**:
  ```
  /var/lib/euai/spacy_plugins/
  ├── fr_core_news_sm/
  ├── pl_core_news_sm/
  └── es_core_news_sm/
  ```

### Model Information

- **Size**: ~10 MB per language (small models)
- **Capabilities**: Tokenization, POS tagging, NER, dependency parsing
- **Accuracy**: General-purpose (suitable for EU AI Act document analysis)

## Development

### Testing

```bash
# Test French model
python -c "import spacy; nlp = spacy.load('/var/lib/euai/spacy_plugins/fr_core_news_sm'); print(nlp('Test français'))"

# Test Polish model
python -c "import spacy; nlp = spacy.load('/var/lib/euai/spacy_plugins/pl_core_news_sm'); print(nlp('Test polski'))"

# Test Spanish model
python -c "import spacy; nlp = spacy.load('/var/lib/euai/spacy_plugins/es_core_news_sm'); print(nlp('Test español'))"
```

### Uninstallation

```bash
# Remove installed models
rm -rf /var/lib/euai/spacy_plugins

# Remove from .env
# SPACY_ENABLE_TIER3_PLUGINS=false
```

## Support

- **Main Repository**: [eu-ai-act-compliance](https://github.com/softregen/eu-ai-act-compliance)
- **Issues**: Please report issues in the main repository with label `plugin:tier3`
- **License Questions**: See LICENSE file or contact authors

## Contributing

Contributions are welcome! Please ensure:

1. All contributions are GPL-3.0 compatible
2. Code follows existing style conventions
3. Installation scripts maintain consent workflow
4. Documentation is updated

## Repository Structure

```
euai-spacy-tier3-plugins/
├── LICENSE                          # GPL-3.0 license
├── README.md                        # This file
├── install.sh                       # Interactive installer (bash)
└── install_spacy_tier3_models.py   # Python installer script
```

## Version History

- **v1.0.0** (2025-10-18): Initial release with FR, PL, ES support

---

**Authors:** Yuriy & Marina Paramonov
**Date:** 2025-10-18
**Copyright:** © 2025 Softregen LLC. All rights reserved.

**License:** GPL-3.0 (see LICENSE file)

---

**Related Repositories:**
- Main System: [softregen/eu-ai-act-compliance](https://github.com/softregen/eu-ai-act-compliance) (MIT)
- This Plugin: [softregen/euai-spacy-tier3-plugins](https://github.com/softregen/euai-spacy-tier3-plugins) (GPL-3.0)
