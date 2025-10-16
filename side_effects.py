import csv

# Consolidated data: Medicines and their respective side effects
medicine_side_effects = {
    "Zocon 150mg Tablet": {
        "Common Side Effects": [
            "Headache", "Nausea", "Stomach pain", "Diarrhea", "Rash", "Vomiting"
        ],
        "Serious Side Effects": [
            "Liver problems (symptoms may include yellowing of the skin or eyes, dark urine)",
            "Severe allergic reactions (e.g., swelling of the face, lips, tongue, or throat; difficulty breathing)"
        ]
    },
    "Sebifin 250mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Stomach upset", "Headache",
            "Skin rash", "Taste disturbances"
        ],
        "Serious Side Effects": [
            "Liver problems (monitoring liver function is recommended during treatment)",
            "Severe skin reactions"
        ]
    },
    "Candid 1% Cream": {
        "Common Side Effects": [
            "Skin irritation", "Redness",
            "Burning or stinging sensation at the application site"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions are rare but possible."
        ]
    },
    "Zole-F 2% Cream": {
        "Common Side Effects": [
            "Burning sensation", "Itching", "Redness at the application site"
        ],
        "Serious Side Effects": [
            "Skin thinning (due to the corticosteroid component)", "Stretch marks"
        ]
    },
    "Ketozol 2% Shampoo": {
        "Common Side Effects": [
            "Dryness or oiliness of the hair and scalp", "Mild irritation", "Itching"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions are uncommon."
        ]
    },
    "Allegra 120mg Tablet": {
        "Common Side Effects": [
            "Headache", "Drowsiness", "Nausea", "Dry mouth"
        ],
        "Serious Side Effects": [
            "Allergic reactions such as rash, itching/swelling (especially of the face/tongue/throat), severe dizziness, or trouble breathing."
        ]
    },
    "Cetzine 10mg Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dry mouth", "Fatigue", "Dizziness"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions including rash, itching/swelling, severe dizziness, or difficulty breathing."
        ]
    },
    "EpiPen Injection": {
        "Common Side Effects": [
            "Increased heart rate", "Sweating", "Nausea or vomiting", "Weakness or shakiness"
        ],
        "Serious Side Effects": [
            "Chest pain", "Severe headache", "Blurred vision", "Shortness of breath", "Severe allergic reactions (paradoxical)"
        ]
    },
    "Avil 25mg Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dizziness", "Blurred vision", "Dry mouth/nose/throat"
        ],
        "Serious Side Effects": [
            "Mental/mood changes (e.g., restlessness, confusion)", "Difficulty urinating", "Fast/irregular heartbeat"
        ]
    },
    "Otrivin 0.05% Nasal Spray": {
        "Common Side Effects": [
            "Nasal irritation or dryness", "Sneezing", "Temporary burning or stinging in the nose"
        ],
        "Serious Side Effects": [
            "Rebound congestion with prolonged use", "Severe allergic reactions (rare)"
        ]
    },
    "Pan 40mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Diarrhea", "Stomach pain", "Headache", "Dizziness", "Flatulence (gas)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (e.g., rash, itching/swelling, severe dizziness, difficulty breathing)",
            "Clostridium difficile-associated diarrhea", "Vitamin B-12 deficiency with long-term use", "Bone fractures with prolonged use"
        ]
    },
    "Nexpro 40mg Tablet": {
        "Common Side Effects": [
            "Headache", "Diarrhea", "Nausea", "Stomach pain", "Constipation", "Dry mouth", "Flatulence (gas)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Clostridium difficile-associated diarrhea", "Vitamin B-12 deficiency with long-term use", "Bone fractures with prolonged use"
        ]
    },
    "Rantac 150mg Tablet": {
        "Common Side Effects": [
            "Headache", "Diarrhea", "Constipation", "Stomach pain"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Liver problems", "Irregular heartbeat", "Blurred vision"
        ],
        "Note": "Ranitidine products have been withdrawn from many markets due to concerns about potential contamination with N-Nitrosodimethylamine (NDMA), a probable human carcinogen. Consult your healthcare provider for alternatives."
    },
    "Digene 200ml Syrup": {
        "Common Side Effects": [
            "Constipation (due to aluminum hydroxide)", "Diarrhea (due to magnesium hydroxide)", "Nausea", "Vomiting"
        ],
        "Serious Side Effects": [
            "Hypermagnesemia (high magnesium levels), especially in individuals with kidney impairment", "Hypophosphatemia (low phosphate levels) with prolonged use"
        ]
    },
    "Gelusil 200ml Suspension": {
        "Common Side Effects": [
            "Constipation", "Diarrhea", "Nausea", "Vomiting"
        ],
        "Serious Side Effects": [
            "Electrolyte imbalances with prolonged use", "Kidney problems in individuals with pre-existing kidney conditions"
        ]
    },
    "Udiliv 300mg Tablet": {
        "Common Side Effects": [
            "Abdominal pain", "Diarrhea", "Nausea", "Rash", "Itching", "Hair thinning"
        ],
        "Serious Side Effects": [
            "Severe right upper abdominal pain", "Persistent vomiting", "Dark urine", "Yellowing of skin or eyes (jaundice)"
        ]
    },
    "Questran 4g Sachet": {
        "Common Side Effects": [
            "Constipation", "Stomach pain", "Nausea", "Indigestion", "Bloating", "Gas"
        ],
        "Serious Side Effects": [
            "Severe abdominal pain with nausea and vomiting", "Black, tarry stools", "Sudden weight loss", "Unusual bleeding or bruising"
        ]
    },
    "Silybon 140mg Tablet": {
        "Common Side Effects": [
            "Gastrointestinal discomfort (e.g., bloating, indigestion)", "Diarrhea", "Nausea", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (e.g., rash, itching/swelling, severe dizziness, difficulty breathing)"
        ]
    },
    "Liv 52 Tablet": {
        "Common Side Effects": [
            "Gastrointestinal disturbances", "Allergic reactions (e.g., rash, itching)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions are rare but possible."
        ],
        "Note": "As this is an herbal supplement, side effects may vary. It's advisable to consult a healthcare provider for personalized information."
    },
    "Hepatoguard 100mg Capsule": {
        "Common Side Effects": [
            "Gastrointestinal discomfort", "Nausea", "Allergic reactions (e.g., skin rash)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions are uncommon but possible."
        ],
        "Note": "Due to its herbal nature, side effects can vary. Consulting a healthcare professional is recommended for detailed information."
    },
    "Wysolone 10mg Tablet": {
        "Common Side Effects": [
            "Increased appetite", "Weight gain", "Insomnia", "Mood swings", "Indigestion"
        ],
        "Serious Side Effects": [
            "High blood pressure", "Osteoporosis (bone thinning)", "Increased risk of infections", "Elevated blood sugar levels", "Eye problems like glaucoma or cataracts"
        ]
    },
        "Duovir 300mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Headache", "Fatigue", "Cough", "Insomnia (difficulty sleeping)", "Rash", "Joint pain",
            "Hair loss", "Fever", "Gastrointestinal disturbances", "Muscle disorders", "General discomfort",
            "Hypersensitivity reactions", "Vomiting", "Loss of appetite", "Abdominal pain", "Abdominal cramps", "Indigestion"
        ],
        "Serious Side Effects": [
            "Bone marrow suppression leading to anemia or neutropenia", "Lactic acidosis and severe hepatomegaly with steatosis",
            "Myopathy (muscle weakness)", "Exacerbation of hepatitis B in co-infected patients upon discontinuation"
        ]
    },
    "Viraday 600mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Vomiting", "Flatulence", "Trouble sleeping", "Headache", "Rash", "Sinusitis",
            "Dizziness", "Abnormal dreams", "Depression", "Anxiety", "Upper respiratory tract infections", "Fatigue"
        ],
        "Serious Side Effects": [
            "Lactic acidosis", "Severe liver problems", "Severe skin reactions",
            "Kidney problems, including kidney failure", "Bone problems such as osteopenia"
        ]
    },
    "Viramune 200mg Tablet": {
        "Common Side Effects": [
            "Tiredness", "Nausea", "Vomiting", "Diarrhea", "Drowsiness", "Headache"
        ],
        "Serious Side Effects": [
            "Severe, life-threatening skin reactions (e.g., Stevens-Johnson syndrome)", "Hepatotoxicity (liver damage), which can be severe or fatal",
            "Severe allergic reactions", "Immune reconstitution syndrome"
        ]
    },
    "Combivir 300mg Tablet": {
        "Common Side Effects": [
            "Headache", "Nausea", "Diarrhea", "Fatigue", "Fever", "Cough", "Insomnia", "Rash", "Muscle pain",
            "Loss of appetite", "Abdominal pain"
        ],
        "Serious Side Effects": [
            "Bone marrow suppression leading to anemia or neutropenia", "Lactic acidosis and severe hepatomegaly with steatosis",
            "Myopathy", "Exacerbation of hepatitis B in co-infected patients upon discontinuation"
        ]
    },
    "Aptivus Capsule": {
        "Common Side Effects": [
            "Diarrhea", "Nausea", "Vomiting", "Headache", "Fatigue", "Fever", "Rash (more common in children)", "Cough"
        ],
        "Serious Side Effects": [
            "Hepatotoxicity, which can be severe or fatal", "Intracranial hemorrhage (bleeding in the brain)", "Severe skin reactions",
            "Hyperglycemia (high blood sugar)", "Increased bleeding in patients with hemophilia"
        ]
    },
        "Glyciphage 500mg Tablet": {
        "Common Side Effects": [
            "Nausea and vomiting", "Diarrhea", "Abdominal pain", "Loss of appetite", "Weakness", "Headache", "Taste disturbance"
        ],
        "Serious Side Effects": [
            "Lactic acidosis (rare but serious, symptoms include weakness, increasing sleepiness, slow heart rate, cold feeling, muscle pain, shortness of breath, stomach pain)",
            "Vitamin B12 deficiency"
        ]
    },
        "Amaryl 2mg Tablet": {
        "Common Side Effects": [
            "Hypoglycemia (low blood sugar)", "Nausea", "Dizziness", "Headache", "Weight gain"
        ],
        "Serious Side Effects": [
            "Severe hypoglycemia (can lead to seizures or loss of consciousness)", "Allergic reactions (skin rash, itching, hives)",
            "Liver problems"
        ]
    },
    "Daonil 5mg Tablet": {
        "Common Side Effects": [
            "Hypoglycemia (low blood sugar)", "Nausea", "Dizziness", "Headache", "Weight gain"
        ],
        "Serious Side Effects": [
            "Severe hypoglycemia", "Allergic reactions (skin rash, itching)", "Liver problems"
        ]
    },
    "Human Actrapid 100IU/mL Injection": {
        "Common Side Effects": [
            "Hypoglycemia (low blood sugar)", "Injection site reactions (redness, swelling, itching)", "Weight gain"
        ],
        "Serious Side Effects": [
            "Severe hypoglycemia", "Allergic reactions (rash, itching, swelling, difficulty breathing)"
        ]
    },
    "Basalog 30/70 Insulin Pen": {
        "Common Side Effects": [
            "Hypoglycemia (low blood sugar)", "Injection site reactions (redness, swelling, itching)", "Weight gain"
        ],
        "Serious Side Effects": [
            "Severe hypoglycemia", "Allergic reactions"
        ]
    },
    "Electral Powder": {
        "Common Side Effects": [
            "Rare, but can include nausea or stomach upset, especially if consumed in large quantities or by individuals with certain medical conditions."
        ],
        "Serious Side Effects": [
            "Electrolyte imbalances, especially in individuals with kidney problems"
        ]
    },
    "Imodium 2mg Capsule (Loperamide)": {
        "Common Side Effects": [
            "Dizziness", "Constipation", "Nausea"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Toxic megacolon"
        ]
    },
    "Norflox-TZ Tablet (Norfloxacin and Tinidazole)": {
        "Common Side Effects": [
            "Nausea, vomiting", "Diarrhea", "Headache", "Dizziness", "Abdominal pain"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Seizures"
        ]
    },
    "Tiorfan 100mg Tablet (Racecadotril)": {
        "Common Side Effects": [
            "Headache", "Rash"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Angioedema (swelling)"
        ]
    },
    "Enterogermina 2 Billion CFU Vial (Bacillus clausii)": {
        "Common Side Effects": [
            "Generally well-tolerated, but some individuals may experience mild gastrointestinal discomfort."
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)."
        ]
    },
    "Asthalin 100mcg Inhaler (Salbutamol)": {
        "Common Side Effects": [
            "Tremors", "Headache", "Rapid heart rate"
        ],
        "Serious Side Effects": [
            "Chest pain", "Irregular heartbeat", "Severe allergic reactions"
        ]
    },
    "Bricanyl 2.5mg Tablet (Terbutaline)": {
        "Common Side Effects": [
            "Tremors", "Headache", "Rapid heart rate"
        ],
        "Serious Side Effects": [
            "Chest pain", "Irregular heartbeat", "Severe allergic reactions"
        ]
    },
    "Budecort 200 Inhaler (Budesonide)": {
        "Common Side Effects": [
            "Sore throat", "Hoarseness", "Oral thrush (fungal infection in the mouth)"
        ],
        "Serious Side Effects": [
            "Adrenal suppression", "Increased risk of infections"
        ]
    },
    "Singulair 10mg Tablet (Montelukast)": {
        "Common Side Effects": [
            "Headache", "Stomach pain"
        ],
        "Serious Side Effects": [
            "Mood changes", "Aggression", "Suicidal thoughts"
        ]
    },
    "Medrol 4mg Tablet (Methylprednisolone)": {
        "Common Side Effects": [
            "Increased appetite", "Weight gain", "Mood changes", "Insomnia"
        ],
        "Serious Side Effects": [
            "Osteoporosis", "Increased risk of infections", "High blood sugar"
        ]
    },
    "Cardace 5mg Tablet (Ramipril)": {
        "Common Side Effects": [
            "Dizziness", "Dry cough", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (angioedema)", "Kidney problems"
        ]
    },
    "Betaloc 50mg Tablet (Metoprolol)": {
        "Common Side Effects": [
            "Fatigue", "Dizziness", "Slow heart rate"
        ],
        "Serious Side Effects": [
            "Shortness of breath", "Chest pain"
        ]
    },
    "Amlong 5mg Tablet (Amlodipine)": {
        "Common Side Effects": [
            "Swelling of the ankles and feet", "Headache", "Dizziness"
        ],
        "Serious Side Effects": [
            "Chest pain"
        ]
    },
    "Telma 40mg Tablet (Telmisartan)": {
        "Common Side Effects": [
            "Dizziness", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Kidney problems"
        ]
    },
    "Losar 50mg Tablet (Losartan)": {
        "Common Side Effects": [
            "Dizziness", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Kidney problems"
        ]
    },
    "Suminat 50mg Tablet (Sumatriptan)": {
        "Common Side Effects": [
            "Tingling or numbness", "Dizziness", "Warm sensation"
        ],
        "Serious Side Effects": [
            "Chest pain", "Severe allergic reactions"
        ]
    },
    "Naprosyn 500mg Tablet (Naproxen)": {
        "Common Side Effects": [
            "Heartburn", "Stomach pain", "Nausea"
        ],
        "Serious Side Effects": [
            "Stomach ulcers", "Bleeding"
        ]
    },
    "Rizact 10mg Tablet (Rizatriptan)": {
        "Common Side Effects": [
            "Dizziness", "Drowsiness", "Dry mouth"
        ],
        "Serious Side Effects": [
            "Chest pain", "Severe allergic reactions"
        ]
    },
    "Frova 45mg Tablet (Frovatriptan)": {
        "Common Side Effects": [
            "Dizziness", "Dry mouth", "Fatigue"
        ],
        "Serious Side Effects": [
            "Chest pain"
        ]
    },
    "Domkal 75mg Tablet (Domperidone)": {
        "Common Side Effects": [
            "Dry mouth", "Headache", "Diarrhea"
        ],
        "Serious Side Effects": [
            "Irregular heartbeat", "Cardiac arrest"
        ]
    },
    "Voveran 50mg Tablet (Diclofenac)": {
        "Common Side Effects": [
            "Heartburn", "Nausea", "Stomach pain"
        ],
        "Serious Side Effects": [
            "Stomach ulcers", "Bleeding"
        ]
    },
    "Myoril 4mg Capsule (Thiocolchicoside)": {
        "Common Side Effects": [
            "Drowsiness", "Nausea", "Stomach pain"
        ],
        "Serious Side Effects": [
            "Seizures", "Allergic reactions"
        ]
    },
    "Zerodol 50mg Tablet (Aceclofenac)": {
        "Common Side Effects": [
            "Heartburn", "Nausea", "Stomach pain"
        ],
        "Serious Side Effects": [
            "Stomach ulcers", "Bleeding"
        ]
    },
    "Flexon-MR Tablet (Paracetamol and Chlorzoxazone)": {
        "Common Side Effects": [
            "Drowsiness", "Dizziness", "Stomach upset"
        ],
        "Serious Side Effects": [
            "Liver damage", "Allergic reactions"
        ]
    },
    "Voltaren Emulgel (Diclofenac)": {
        "Common Side Effects": [
            "Skin irritation", "Redness", "Itching"
        ],
        "Serious Side Effects": [
            "Allergic reactions"
        ]
    },
    "Acitrom 2mg Tablet (Acenocoumarol)": {
        "Common Side Effects": [
            "Increased bleeding risk", "Bruising"
        ],
        "Serious Side Effects": [
            "Severe bleeding"
        ]
    },
    "Clopilet 75mg Tablet (Clopidogrel)": {
        "Common Side Effects": [
            "Increased bleeding risk", "Bruising"
        ],
        "Serious Side Effects": [
            "Severe bleeding"
        ]
    },
    "Amlong 5mg Tablet (Amlodipine)": {
        "Common Side Effects": [
            "Swelling of the ankles and feet", "Headache", "Dizziness"
        ],
        "Serious Side Effects": [
            "Chest pain"
        ]
    },
    "Neurobion 1ml Injection (Vitamin B Complex)": {
        "Common Side Effects": [
            "Injection site reactions", "Allergic reactions"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions"
        ]
    },
    "Citicoline 500mg Tablet": {
        "Common Side Effects": [
            "Stomach upset", "Insomnia", "Headache"
        ],
        "Serious Side Effects": [
            "Allergic reactions"
        ]
    },
    "Liv 52 Syrup": {
        "Common Side Effects": [
            "Gastrointestinal disturbances"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)"
        ]
    },
    "Silybon 140mg Tablet": {
        "Common Side Effects": [
            "Gastrointestinal discomfort (e.g., bloating, indigestion)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)"
        ]
    },
    "Essentiale-L Capsule": {
        "Common Side Effects": [
            "Generally well-tolerated, but gastrointestinal disturbances can occur."
        ],
        "Serious Side Effects": [
            "Allergic reactions (rare)"
        ]
    },
    "Livogen 250mg Tablet": {
        "Common Side Effects": [
            "Gastrointestinal discomfort (nausea, constipation, diarrhea)"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)"
        ]
    },
    "Liv.52 DS Tablet": {
        "Common Side Effects": [
            "Gastrointestinal disturbances"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)"
        ]
    },
    "Lariago 250mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Diarrhea"
        ],
        "Serious Side Effects": [
            "Vision changes", "Muscle weakness"
        ]
    },
    "Malirid 15mg Tablet": {
        "Common Side Effects": [
            "Headache", "Dizziness", "Nausea"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Liver problems"
        ]
    },
    "Artefan 20/120mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Abdominal pain"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Cardiac issues"
        ]
    },
    "Coartem 20/120mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Abdominal pain"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Cardiac issues"
        ]
    },
    "Riamet 20/120mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Abdominal pain"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Cardiac issues"
        ]
    },
    "Zovirax 400mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Headache"
        ],
        "Serious Side Effects": [
            "Kidney problems", "Neurological issues"
        ]
    },
    "Zovirax 800mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Headache"
        ],
        "Serious Side Effects": [
            "Kidney problems", "Neurological issues"
        ]
    },
    "Crocin 650mg Tablet": {
        "Common Side Effects": [
            "Generally safe but can cause allergic reactions in some individuals."
        ],
        "Serious Side Effects": [
            "Liver damage", "Allergic reactions"
        ]
    },
    "Calpol 250mg/5ml Suspension": {
        "Common Side Effects": [
            "Generally safe, but can cause allergic reactions in some cases."
        ],
        "Serious Side Effects": [
            "Liver damage", "Allergic reactions"
        ]
    },
    "Zovirax 5% Cream": {
        "Common Side Effects": [
            "Mild burning", "Stinging"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions"
        ]
    },
    "Electral Powder": {
        "Common Side Effects": [
            "Rare, but can include nausea or stomach upset."
        ],
        "Serious Side Effects": [
            "Electrolyte imbalances, especially in individuals with kidney problems."
        ]
    },
    "Caripill Tablet": {
        "Common Side Effects": [
            "Gastrointestinal discomfort"
        ],
        "Serious Side Effects": [
            "Allergic reactions (rare)"
        ]
    },
    "Multivite Capsule": {
        "Common Side Effects": [
            "Rare but possible gastrointestinal disturbances or allergic reactions."
        ],
        "Serious Side Effects": [
            "Severe allergic reactions (rare)"
        ]
    },
    "Ciplox 500mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Tendon damage"
        ]
    },
    "Taxim-O 200mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Seizures"
        ]
    },
    "Oflox 200mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Diarrhea", "Headache"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Tendon damage"
        ]
    },
    "Dolo 650mg Tablet": {
        "Common Side Effects": [
            "Generally safe but can cause allergic reactions in some individuals."
        ],
        "Serious Side Effects": [
            "Liver damage", "Allergic reactions"
        ]
    },
    "Vaccination": {
        "Common Side Effects": [
            "Pain, swelling, or redness at the injection site", "Fever", "Headache", "Fatigue"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions"
        ]
    },
    "Antiviral drugs": {
        "Common Side Effects": [
            "Varies depending on the drug. Nausea, vomiting, headache, and diarrhea are common."
        ],
        "Serious Side Effects": [
            "Varies depending on the drug. Liver damage, kidney damage, and severe allergic reactions can occur."
        ]
    },
    "IV fluids": {
        "Common Side Effects": [
            "Swelling", "Pain at the insertion site"
        ],
        "Serious Side Effects": [
            "Fluid overload", "Infection"
        ]
    },
    "Blood transfusions": {
        "Common Side Effects": [
            "Fever", "Chills", "Hives"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Infection", "Transfusion-related acute lung injury"
        ]
    },
    "Liver transplant": {
        "Common Side Effects": [
            "Infection", "Rejection", "Bile duct problems"
        ],
        "Serious Side Effects": [
            "Organ failure"
        ]
    },
    "Baraclude 0.5mg Tablet": {
        "Common Side Effects": [
            "Headache", "Fatigue", "Nausea"
        ],
        "Serious Side Effects": [
            "Liver problems", "Lactic acidosis"
        ]
    },
    "Hepbest 300mg Tablet": {
        "Common Side Effects": [
            "Headache", "Fatigue", "Nausea"
        ],
        "Serious Side Effects": [
            "Liver problems", "Kidney problems"
        ]
    },
    "Engerix-B Injection": {
        "Common Side Effects": [
            "Pain, redness, or swelling at the injection site", "Fever", "Headache", "Fatigue"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions"
        ]
    },
    "Genevac-B Injection": {
        "Common Side Effects": [
            "Pain, redness, or swelling at the injection site", "Fever", "Headache", "Fatigue"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions"
        ]
    },
    "Hepcinat 400mg Tablet": {
        "Common Side Effects": [
            "Fatigue", "Headache", "Nausea"
        ],
        "Serious Side Effects": [
            "Liver damage"
        ]
    },
    "Ledviclear Tablet": {
        "Common Side Effects": [
            "Fatigue", "Headache", "Nausea"
        ],
        "Serious Side Effects": [
            "Liver damage"
        ]
    },
    "Daklinza 60mg Tablet": {
        "Common Side Effects": [
            "Fatigue", "Headache", "Nausea"
        ],
        "Serious Side Effects": [
            "Liver damage"
        ]
    },
    "Ribavirin 200mg Tablet": {
        "Common Side Effects": [
            "Fatigue", "Headache", "Nausea"
        ],
        "Serious Side Effects": [
            "Anemia", "Birth defects"
        ]
    },
    "Platelet transfusions": {
        "Common Side Effects": [
            "Fever", "Chills", "Hives"
        ],
        "Serious Side Effects": [
            "Severe allergic reactions", "Infection"
        ]
    },
    "Alcohol cessation": {
        "Common Side Effects": [
            "Withdrawal symptoms (tremors, anxiety, sweating, nausea)"
        ],
        "Serious Side Effects": [
            "Delirium tremens", "Seizures"
        ]
    },
    "Corticosteroids": {
        "Common Side Effects": [
            "Increased appetite", "Weight gain", "Mood changes"
        ],
        "Serious Side Effects": [
            "Osteoporosis", "Increased risk of infections", "High blood sugar"
        ]
    },
    "Nutritional support": {
        "Common Side Effects": [
            "Nausea", "Diarrhea"
        ],
        "Serious Side Effects": [
            "Infection", "Electrolyte imbalances"
        ]
    },
    "Rifadin 450mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Loss of appetite"
        ],
        "Serious Side Effects": [
            "Liver damage", "Allergic reactions"
        ]
    },
    "Inhacef 300mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Diarrhea"
        ],
        "Serious Side Effects": [
            "Allergic reactions", "Seizures"
        ]
    },
    "Pyrazid 500mg Tablet": {
        "Common Side Effects": [
            "Nausea", "Vomiting", "Loss of appetite"
        ],
        "Serious Side Effects": [
            "Liver damage", "Gout"
        ]
    },
    "Embid 400mg Tablet": {
        "Common Side Effects": [
            "Vision changes", "Headache", "Nausea"
        ],
        "Serious Side Effects": [
            "Optic neuritis"
        ]
    },
    "Stramycin 1g Injection": {
        "Common Side Effects": [
            "Pain at the injection site", "Nausea", "Vomiting"
        ],
        "Serious Side Effects": [
            "Allergic reactions", "Kidney damage"
        ]
    },
    "Cheston Cold Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dry mouth", "Dizziness"
        ],
        "Serious Side Effects": [
            "Allergic reactions"
        ]
    },
    "Allerhin Cold Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dry mouth", "Dizziness"
        ],
        "Serious Side Effects": [
            "Allergic reactions"
        ]
    },
    "Sinamum Cold n Flu Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dry mouth", "Dizziness"
        ],
        "Serious Side Effects": [
            "Allergic reactions"
        ]
    },
    "D-Cold Total Tablet": {
        "Common Side Effects": [
            "Drowsiness", "Dry mouth", "Dizziness"
        ],
    }
}
# Output CSV file name
output_file = 'datasets/side_effects.csv'

# Writing data to the CSV file
with open(output_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    
    # Writing the header row
    writer.writerow(["Medicine", "Common Side Effects", "Serious Side Effects"])
    
    # Writing the data rows
    for medicine, effects in medicine_side_effects.items():
        common_effects = ", ".join(effects.get("Common Side Effects", []))
        serious_effects = ", ".join(effects.get("Serious Side Effects", []))
        writer.writerow([medicine, common_effects, serious_effects])

print(f"Data has been written to {output_file}")
