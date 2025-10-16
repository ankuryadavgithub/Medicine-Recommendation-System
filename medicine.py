import csv

data = [
    {"Disease": "Fungal infection", "Medicines": ['Zocon 150mg Tablet', 'Sebifin 250mg Tablet', 'Candid 1% Cream', 'Zole-F 2% Cream', 'Ketozol 2% Shampoo']},
    {"Disease": "Allergy", "Medicines": ['Allegra 120mg Tablet', 'Cetzine 10mg Tablet', 'EpiPen Injection', 'Avil 25mg Tablet', 'Otrivin 0.05% Nasal Spray']},
    {"Disease": "GERD", "Medicines": ['Pan 40mg Tablet', 'Nexpro 40mg Tablet', 'Rantac 150mg Tablet', 'Digene 200ml Syrup', 'Gelusil 200ml Suspension']},
    {"Disease": "Chronic cholestasis", "Medicines": ['Udiliv 300mg Tablet', 'Questran 4g Sachet', 'Silybon 140mg Tablet', 'Liv 52 Tablet', 'Hepatoguard 100mg Capsule']},
    {"Disease": "Drug Reaction", "Medicines": ['Allegra 120mg Tablet', 'Cetzine 10mg Tablet', 'EpiPen Injection', 'Wysolone 10mg Tablet', 'Avil 25mg Tablet']},
    {"Disease": "Peptic ulcer disease", "Medicines": ['Pan 40mg Tablet', 'Nexpro 40mg Tablet', 'Rantac 150mg Tablet', 'Digene 200ml Syrup', 'Gelusil 200ml Suspension']},
    {"Disease": "AIDS", "Medicines": ['Duovir 300mg Tablet', 'Viraday 600mg Tablet', 'Viramune 200mg Tablet', 'Combivir 300mg Tablet', 'Aptivus Capsule']},
    {"Disease": "Diabetes", "Medicines": ['Glyciphage 500mg Tablet', 'Amaryl 2mg Tablet', 'Daonil 5mg Tablet', 'Human Actrapid 100IU/mL Injection', 'Basalog 30/70 Insulin Pen']},
    {"Disease": "Gastroenteritis", "Medicines": ['Electral Powder', 'Imodium 2mg Capsule', 'Norflox-TZ Tablet', 'Tiorfan 100mg Tablet', 'Enterogermina 2 Billion CFU Vial']},
    {"Disease": "Bronchial Asthma", "Medicines": ['Asthalin 100mcg Inhaler', 'Bricanyl 2.5mg Tablet', 'Budecort 200 Inhaler', 'Singulair 10mg Tablet', 'Medrol 4mg Tablet']},
    {"Disease": "Hypertension", "Medicines": ['Cardace 5mg Tablet', 'Betaloc 50mg Tablet', 'Amlong 5mg Tablet', 'Telma 40mg Tablet', 'Losar 50mg Tablet']},
    {"Disease": "Migraine", "Medicines": ['Suminat 50mg Tablet', 'Naprosyn 500mg Tablet', 'Rizact 10mg Tablet', 'Frova 45mg Tablet', 'Domkal 75mg Tablet']},
    {"Disease": "Cervical spondylosis", "Medicines": ['Voveran 50mg Tablet', 'Myoril 4mg Capsule', 'Zerodol 50mg Tablet', 'Flexon-MR Tablet', 'Voltaren Emulgel']},
    {"Disease": "Paralysis (brain hemorrhage)", "Medicines": ['Acitrom 2mg Tablet', 'Clopilet 75mg Tablet', 'Amlong 5mg Tablet', 'Neurobion 1ml Injection', 'Citicoline 500mg Tablet']},
    {"Disease": "Jaundice", "Medicines": ['Liv 52 Syrup', 'Silybon 140mg Tablet', 'Essentiale-L Capsule', 'Livogen 250mg Tablet', 'Liv.52 DS Tablet']},
    {"Disease": "Malaria", "Medicines": ['Lariago 250mg Tablet', 'Malirid 15mg Tablet', 'Artefan 20/120mg Tablet', 'Coartem 20/120mg Tablet', 'Riamet 20/120mg Tablet']},
    {"Disease": "Chicken pox", "Medicines": ['Zovirax 400mg Tablet', 'Zovirax 800mg Tablet', 'Crocin 650mg Tablet', 'Calpol 250mg/5ml Suspension', 'Zovirax 5% Cream']},
    {"Disease": "Dengue", "Medicines": ['Electral Powde', 'Crocin 650mg Tablet', 'Calpol 250mg/5ml Suspension', 'Caripill Tablet', 'Multivite Capsule']},
    {"Disease": "Typhoid", "Medicines": ['Ciplox 500mg Tablet', 'Taxim-O 200mg Tablet', 'Oflox 200mg Tablet', 'Electral Powder', 'Dolo 650mg Tablet']},
    {"Disease": "hepatitis A", "Medicines": ['Vaccination', 'Antiviral drugs', 'IV fluids', 'Blood transfusions', 'Liver transplant']},
    {"Disease": "Hepatitis B", "Medicines": ['Baraclude 0.5mg Tablet', 'Hepbest 300mg Tablet', 'Engerix-B Injection', 'Genevac-B Injection', 'Liv 52 Syrup']},
    {"Disease": "Hepatitis C", "Medicines": ['Hepcinat 400mg Tablet', 'Ledviclear Tablet', 'Daklinza 60mg Tablet', 'Ribavirin 200mg Tablet', 'Liv 52 Syrup']},
    {"Disease": "Hepatitis D", "Medicines": ['Antiviral drugs', 'IV fluids', 'Blood transfusions', 'Platelet transfusions', 'Liver transplant']},
    {"Disease": "Hepatitis E", "Medicines": ['Alcohol cessation', 'Corticosteroids', 'IV fluids', 'Liver transplant', 'Nutritional support']},
    {"Disease": "Alcoholic hepatitis", "Medicines": ['Liv 52 DS Tablet', 'Silybon 140mg Tablet', 'Hepatoguard 100mg Capsule', 'Essentiale-L Capsule', 'Livogen 250mg Tablet']},
    {"Disease": "Tuberculosis", "Medicines": ['Rifadin 450mg Tablet', 'Inhacef 300mg Tablet', 'Pyrazid 500mg Tablet', 'Embid 400mg Tablet', 'Stramycin 1g Injection']},
    {"Disease": "Common Cold", "Medicines": ['Cheston Cold Tablet', 'Allerhin Cold Tablet', 'Sinamum Cold n Flu Tablet', 'D-Cold Total Tablet', 'Crocin Cold and Flu Tablet']},
    {"Disease": "Pneumonia", "Medicines": ['Augmentin 625mg Tablet', 'Azithral 500mg Tablet', 'Claforan 1g Injection', 'Xorimax 400mg Tablet', 'Cefexime 250mg Tablet']},
    {"Disease": "Dimorphic hemmorhoids(piles)", "Medicines": ['Nitroglycerin', 'Aspirin', 'Beta-blockers', 'Calcium channel blockers', 'Thrombolytic drugs']},
    {"Disease": "Heart attack", "Medicines": ['Ecosprin 150mg Tablet', 'Clopilet 75mg Tablet', 'Atorvast 10mg Tablet', 'Metcard 2.5mg Tablet', 'Nitro Quick 0.4mg Sublingual Tablet']},
    {"Disease": "Varicose veins", "Medicines": ['Daflon 500mg Tablet', 'Venoruton 300mg Capsule', 'Rutin 500mg Tablet', 'Veno-guard 100mg Capsule', 'Venofort 100mg Tablet']},
    {"Disease": "Hypothyroidism", "Medicines": ['Eltroxin 50mcg Tablet', 'Thyronorm 50mcg Tablet', 'Eutirox 75mcg Tablet', 'Thyrox 100mcg Tablet', 'L-Throid 50mcg Tablet']},
    {"Disease": "Hyperthyroidism", "Medicines": ['Tapazole 10mg Tablet', 'Neomercazole 5mg Tablet', 'Thyrocet 50mg Tablet', 'Thyrostat 50mg Tablet', 'Antithyro 5mg Tablet']},
    {"Disease": "Hypoglycemia", "Medicines": ['Glucagon Injection', 'Glucose Tablets', 'Dextrose 50% Injection', 'Proglycem ', 'Baqsimi ']},
    {"Disease": "Osteoarthristis", "Medicines": ['Aceclofenac 100mg Tablet', 'Orthodex Gel', 'Jointace DN Tablet', 'Etodolac 300mg Tablet', 'Orcerin GM Tablet']},
    {"Disease": "Arthritis", "Medicines": ['Ibuprofen 400mg Tablet', 'Celecoxib 200mg Capsule', 'Sulfasalazine 500mg Tablet', 'Prednisolone 10mg Tablet', 'Etanercept 25mg Injection']},
    {"Disease": "(vertigo) Paroymsal Positional Vertigo", "Medicines": ['Meclizine 25mg Tablet', 'Diazepam 5mg Tablet', 'Verapamil 40mg Tablet', 'Metoclopramide 10mg Tablet', ' Scopolamine 0.5mg Transdermal Patch']},
    {"Disease": "Acne", "Medicines": ['Adapalene 0.1% Gel', 'Tretinoin 0.025% Cream', 'Doxycycline 100mg Capsule', 'Isotretinoin 20mg Capsule', 'Benzoyl Peroxide 2.5% Gel']},
    {"Disease": "Urinary tract infection", "Medicines": ['Nitrofurantoin 100mg Capsule', 'Fosfomycin 3g Sachet', 'Trimethoprim/Sulfamethoxazole 160mg/800mg Tablet', 'Cephalexin 500mg Capsule', 'Clavulanic Acid 500mg/125mg Tablet']},
    {"Disease": "Psoriasis", "Medicines": ['Calcipotriene 0.005% Ointment', 'Cyclosporine 100mg Capsule', 'Acitretin 25mg Capsule', 'Etanercept 50mg Injection', 'Apremilast 30mg Tablet']},
    {"Disease": "Impetigo", "Medicines": ['Mupirocin 2% Ointment', 'Retapamulin 1% Ointment', 'Cephalexin 500mg Capsule', 'Amoxicillin-Clavulanate 500mg/125mg Tablet', 'Clindamycin 300mg Capsule']}
]

output_file = 'datasets/disease_medicines.csv'

# Determine the maximum number of medicines
max_medicines = max(len(entry["Medicines"]) for entry in data)

# Prepare the header row
header = ["Disease"] + [f"Medicine {i+1}" for i in range(max_medicines)]

# Write data to CSV file
with open(output_file, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(header)  # Write the header row
    
    for entry in data:
        row = [entry["Disease"]] + entry["Medicines"]
        # Pad the row with empty strings if it has fewer medicines than max_medicines
        row += [''] * (max_medicines - len(entry["Medicines"]))
        writer.writerow(row)

print(f"Data has been written to {output_file}")
