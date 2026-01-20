import json

target_locales = {
    "vi": "Vietnamese",
    "en": "English",
    "zh": "Chinese",
    "ko": "Korean",
    "ja": "Japanese",
    "de": "German",
    "it": "Italian",
    "es": "Spanish",
    "fr": "French"
}

with open('voices.json', 'r') as f:
    voices = json.load(f)

recommended = {}

for v in voices:
    lang_code = v['Locale'].split('-')[0]
    if lang_code in target_locales:
        if lang_code not in recommended:
            recommended[lang_code] = []
        # Prefer "Neural" voices
        if "Neural" in v['ShortName']:
            recommended[lang_code].append(v['ShortName'])

for lang, code in target_locales.items():
    print(f"--- {code} ({lang}) ---")
    # Print first few matches
    if lang in recommended:
        for r in recommended[lang][:2]:
            print(r)
    else:
        print("No voices found")
