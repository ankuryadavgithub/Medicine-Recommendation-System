import json

with open('Medicine Recommendation System.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb.get('cells', []):
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if "user_symptoms = [s.strip() for s in symptoms.split(',')]\\n" in line or "user_symptoms = [s.strip() for s in symptoms.split(',')" in line:
                cell['source'][i] = line.replace(
                    "user_symptoms = [s.strip() for s in symptoms.split(',')]",
                    "user_symptoms = [s.strip() for s in symptoms.split(',') if s.strip()]"
                )

with open('Medicine Recommendation System.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
