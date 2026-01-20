#!/usr/bin/env python3
"""
Generate models.json for frontend
Run: python3 gen_models_json.py
"""

import json
import sys
import os

# Add parent directory to path to import models_config
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'agents2Backend'))

from models_config import get_all_models

def main():
    models = get_all_models()
    
    # Map category to capabilities
    category_capabilities = {
        "code": ["code", "debug", "explain"],
        "general": ["text", "reasoning", "analysis"],
        "study": ["education", "quiz", "explanation"]
    }
    
    data = {
        "models": [
            {
                "id": model.id,
                "name": model.name,
                "provider": model.provider,
                "category": model.category,
                "context_length": model.context_window or 8192,
                "pricing": "free" if model.is_free else "paid",
                "description": model.description or "",
                "capabilities": category_capabilities.get(model.category, ["text"]),
                "recommended_for": model.recommended_for or ""
            }
            for model in models
        ],
        "total": len(models),
        "generated_at": "2026-01-19"
    }
    
    # Save to file
    with open('models.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Generated models.json with {len(models)} models")
    print(f"📁 Saved to: {os.path.abspath('models.json')}")
    
    # Print summary
    free_count = sum(1 for m in models if m.is_free)
    paid_count = len(models) - free_count
    print(f"   🆓 Free: {free_count}")
    print(f"   💎 Paid: {paid_count}")
    
    # Also print for easy copy-paste
    print("\n" + "="*60)
    print("📋 COPY THIS TO YOUR INDEX.HTML:")
    print("="*60 + "\n")
    print("const MODELS_DATA = " + json.dumps(data, indent=2, ensure_ascii=False) + ";")

if __name__ == "__main__":
    main()
