pip install googletrans

import json
from googletrans import Translator  # pip install googletrans==4.0.0-rc1

# Input and output file paths
input_path = "en-US.json"
output_path = "en-US-fa.json"

translator = Translator()

def translate_values(obj):
    if isinstance(obj, dict):
        return {k: translate_values(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [translate_values(i) for i in obj]
    elif isinstance(obj, str):
        # Translate only non-empty strings
        if obj.strip():
            try:
                return translator.translate(obj, src='en', dest='fa').text
            except Exception as e:
                print(f"Error translating '{obj}': {e}")
                return obj
        return obj
    else:
        return obj

# Load JSON
with open(input_path, "r", encoding="utf-8") as f:
    data = json.load(f)

# Translate
translated_data = translate_values(data)

# Save JSON
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(translated_data, f, ensure_ascii=False, indent=2)

print(f"✅ Translation complete. Saved to {output_path}")
