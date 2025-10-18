#!/usr/bin/env python3
"""
Install spaCy Tier 3 Models (GPL/LGPL Languages)

Authors: Yuriy & Marina Paramonov
Date: 2025-10-13
Copyright (c) 2025 Softregen LLC. All rights reserved.

Installs spaCy Tier 3 models for French, Polish, and Spanish.
These models use GPL/LGPL licenses and require explicit user consent.

Tier 3 Languages (GPL/LGPL):
- French (fr): fr_core_news_sm (GPL)
- Polish (pl): pl_core_news_sm (GPL)
- Spanish (es): es_core_news_sm (GPL)
"""

import argparse
import subprocess
import sys
from pathlib import Path

# Tier 3 model specifications (GPL/LGPL licensed)
TIER3_MODELS = {
    "fr": {
        "model": "fr_core_news_sm",
        "license": "GPL-3.0",
        "description": "French core model (small)"
    },
    "pl": {
        "model": "pl_core_news_sm",
        "license": "GPL-3.0",
        "description": "Polish core model (small)"
    },
    "es": {
        "model": "es_core_news_sm",
        "license": "GPL-3.0",
        "description": "Spanish core model (small)"
    }
}


def print_license_warning():
    """Print GPL/LGPL license warning"""
    print("=" * 80)
    print("IMPORTANT: GPL/LGPL LICENSE NOTICE")
    print("=" * 80)
    print()
    print("You are about to install spaCy models licensed under GPL-3.0.")
    print()
    print("These licenses require that:")
    print("1. GPL-3.0: If you distribute software using these models, your")
    print("   software must also be licensed under GPL-3.0 (copyleft).")
    print()
    print("2. Commercial use: You may use these models in commercial applications,")
    print("   but the GPL requirements still apply.")
    print()
    print("Models to be installed:")
    for lang_code, info in TIER3_MODELS.items():
        print(f"  - {lang_code.upper()}: {info['model']} ({info['license']})")
        print(f"    {info['description']}")
    print()
    print("By proceeding, you acknowledge that you understand these license")
    print("requirements and agree to comply with them.")
    print("=" * 80)
    print()


def install_tier3_models(auto_consent=False):
    """Install Tier 3 spaCy models

    Args:
        auto_consent: If True, automatically agree to GPL-3.0 license terms (non-interactive mode)
    """

    print_license_warning()

    # Request user consent (unless auto-consent is enabled)
    if auto_consent:
        print("✅ Auto-consent enabled (--yes flag). Agreeing to GPL-3.0 license terms.")
        consent = "yes"
    else:
        consent = input("Do you agree to the GPL-3.0 license terms? (yes/no): ").strip().lower()

    if consent not in ["yes", "y"]:
        print("\n❌ Installation cancelled. User did not agree to license terms.")
        sys.exit(0)

    print("\n✅ User agreed to GPL-3.0 license terms.")
    print("\nInstalling Tier 3 models...\n")

    successful = []
    failed = []

    for lang_code, info in TIER3_MODELS.items():
        model_name = info["model"]
        print(f"📦 Installing {lang_code.upper()}: {model_name}...")

        try:
            # Install model using uv
            result = subprocess.run(
                ["uv", "run", "python", "-m", "spacy", "download", model_name],
                capture_output=True,
                text=True,
                check=False
            )

            if result.returncode == 0:
                print(f"✅ {lang_code.upper()}: {model_name} installed successfully")
                successful.append(lang_code)
            else:
                print(f"❌ {lang_code.upper()}: {model_name} installation failed")
                print(f"   Error: {result.stderr}")
                failed.append(lang_code)

        except Exception as e:
            print(f"❌ {lang_code.upper()}: {model_name} installation error: {e}")
            failed.append(lang_code)

        print()

    # Print summary
    print("=" * 80)
    print("INSTALLATION SUMMARY")
    print("=" * 80)
    print(f"\nSuccessfully installed: {len(successful)}/{len(TIER3_MODELS)} models")

    if successful:
        print("\n✅ Installed models:")
        for lang in successful:
            print(f"  - {lang.upper()}: {TIER3_MODELS[lang]['model']}")

    if failed:
        print("\n❌ Failed models:")
        for lang in failed:
            print(f"  - {lang.upper()}: {TIER3_MODELS[lang]['model']}")

    print("\n" + "=" * 80)

    if successful:
        print("\n✅ Tier 3 models installation complete!")
        print("\nTo enable Tier 3 models in your application, set:")
        print("  export SPACY_ENABLE_TIER3_PLUGINS=true")
        print("\nOr in your .env file:")
        print("  SPACY_ENABLE_TIER3_PLUGINS=true")
    else:
        print("\n❌ No models were successfully installed.")
        sys.exit(1)


def main():
    """Main entry point with argument parsing"""
    parser = argparse.ArgumentParser(
        description="Install spaCy Tier 3 models (GPL-licensed: French, Polish, Spanish)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode (requires user consent)
  python install_spacy_tier3_models.py

  # Non-interactive mode (auto-consent)
  python install_spacy_tier3_models.py --yes

  # Show help
  python install_spacy_tier3_models.py --help

Note:
  Tier 3 models are licensed under GPL-3.0, which requires that any
  derivative works also be licensed under GPL-3.0 (copyleft).
        """
    )

    parser.add_argument(
        "--yes", "-y",
        action="store_true",
        help="Automatically agree to GPL-3.0 license terms (non-interactive mode)"
    )

    args = parser.parse_args()

    # Install models with or without auto-consent
    install_tier3_models(auto_consent=args.yes)


if __name__ == "__main__":
    main()
