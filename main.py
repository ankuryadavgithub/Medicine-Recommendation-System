import pandas as pd
import numpy as np
import pickle
from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

# Load models and datasets
RandomForest = pickle.load(open('models/RandomForest.pkl', 'rb'))

sym_des = pd.read_csv("datasets/symtoms_df.csv")
precautions = pd.read_csv("datasets/precautions_df.csv")
workout = pd.read_csv("datasets/workout_df.csv")
description = pd.read_csv("datasets/description.csv")
side_effects = pd.read_csv('datasets/side_effects.csv')
diets = pd.read_csv("datasets/diets.csv")
medicines_df = pd.read_csv("datasets/medicine.csv")

symptoms_dict = {'itching': 0, 'skin_rash': 1, 'nodal_skin_eruptions': 2, 'continuous_sneezing': 3, 'shivering': 4, 'chills': 5, 'joint_pain': 6, 'stomach_pain': 7, 'acidity': 8, 'ulcers_on_tongue': 9, 'muscle_wasting': 10, 'vomiting': 11, 'burning_micturition': 12, 'spotting_ urination': 13, 'fatigue': 14, 'weight_gain': 15, 'anxiety': 16, 'cold_hands_and_feets': 17, 'mood_swings': 18, 'weight_loss': 19, 'restlessness': 20, 'lethargy': 21, 'patches_in_throat': 22, 'irregular_sugar_level': 23, 'cough': 24, 'high_fever': 25, 'sunken_eyes': 26, 'breathlessness': 27, 'sweating': 28, 'dehydration': 29, 'indigestion': 30, 'headache': 31, 'yellowish_skin': 32, 'dark_urine': 33, 'nausea': 34, 'loss_of_appetite': 35, 'pain_behind_the_eyes': 36, 'back_pain': 37, 'constipation': 38, 'abdominal_pain': 39, 'diarrhoea': 40, 'mild_fever': 41, 'yellow_urine': 42, 'yellowing_of_eyes': 43, 'acute_liver_failure': 44, 'fluid_overload': 45, 'swelling_of_stomach': 46, 'swelled_lymph_nodes': 47, 'malaise': 48, 'blurred_and_distorted_vision': 49, 'phlegm': 50, 'throat_irritation': 51, 'redness_of_eyes': 52, 'sinus_pressure': 53, 'runny_nose': 54, 'congestion': 55, 'chest_pain': 56, 'weakness_in_limbs': 57, 'fast_heart_rate': 58, 'pain_during_bowel_movements': 59, 'pain_in_anal_region': 60, 'bloody_stool': 61, 'irritation_in_anus': 62, 'neck_pain': 63, 'dizziness': 64, 'cramps': 65, 'bruising': 66, 'obesity': 67, 'swollen_legs': 68, 'swollen_blood_vessels': 69, 'puffy_face_and_eyes': 70, 'enlarged_thyroid': 71, 'brittle_nails': 72, 'swollen_extremeties': 73, 'excessive_hunger': 74, 'extra_marital_contacts': 75, 'drying_and_tingling_lips': 76, 'slurred_speech': 77, 'knee_pain': 78, 'hip_joint_pain': 79, 'muscle_weakness': 80, 'stiff_neck': 81, 'swelling_joints': 82, 'movement_stiffness': 83, 'spinning_movements': 84, 'loss_of_balance': 85, 'unsteadiness': 86, 'weakness_of_one_body_side': 87, 'loss_of_smell': 88, 'bladder_discomfort': 89, 'foul_smell_of urine': 90, 'continuous_feel_of_urine': 91, 'passage_of_gases': 92, 'internal_itching': 93, 'toxic_look_(typhos)': 94, 'depression': 95, 'irritability': 96, 'muscle_pain': 97, 'altered_sensorium': 98, 'red_spots_over_body': 99, 'belly_pain': 100, 'abnormal_menstruation': 101, 'dischromic _patches': 102, 'watering_from_eyes': 103, 'increased_appetite': 104, 'polyuria': 105, 'family_history': 106, 'mucoid_sputum': 107, 'rusty_sputum': 108, 'lack_of_concentration': 109, 'visual_disturbances': 110, 'receiving_blood_transfusion': 111, 'receiving_unsterile_injections': 112, 'coma': 113, 'stomach_bleeding': 114, 'distention_of_abdomen': 115, 'history_of_alcohol_consumption': 116, 'fluid_overload.1': 117, 'blood_in_sputum': 118, 'prominent_veins_on_calf': 119, 'palpitations': 120, 'painful_walking': 121, 'pus_filled_pimples': 122, 'blackheads': 123, 'scurring': 124, 'skin_peeling': 125, 'silver_like_dusting': 126, 'small_dents_in_nails': 127, 'inflammatory_nails': 128, 'blister': 129, 'red_sore_around_nose': 130, 'yellow_crust_ooze': 131}
diseases_list = {15: 'Fungal infection', 4: 'Allergy', 16: 'GERD', 9: 'Chronic cholestasis', 14: 'Drug Reaction', 33: 'Peptic ulcer diseae', 1: 'AIDS', 12: 'Diabetes ', 17: 'Gastroenteritis', 6: 'Bronchial Asthma', 23: 'Hypertension ', 30: 'Migraine', 7: 'Cervical spondylosis', 32: 'Paralysis (brain hemorrhage)', 28: 'Jaundice', 29: 'Malaria', 8: 'Chicken pox', 11: 'Dengue', 37: 'Typhoid', 40: 'hepatitis A', 19: 'Hepatitis B', 20: 'Hepatitis C', 21: 'Hepatitis D', 22: 'Hepatitis E', 3: 'Alcoholic hepatitis', 36: 'Tuberculosis', 10: 'Common Cold', 34: 'Pneumonia', 13: 'Dimorphic hemmorhoids(piles)', 18: 'Heart attack', 39: 'Varicose veins', 26: 'Hypothyroidism', 24: 'Hyperthyroidism', 25: 'Hypoglycemia', 31: 'Osteoarthristis', 5: 'Arthritis', 0: '(vertigo) Paroymsal  Positional Vertigo', 2: 'Acne', 38: 'Urinary tract infection', 35: 'Psoriasis', 27: 'Impetigo'}

def get_predicted_value(patient_symptoms):
    input_vector = np.zeros(len(symptoms_dict))
    for item in patient_symptoms:
        if item in symptoms_dict:
            input_vector[symptoms_dict[item]] = 1
    return diseases_list[RandomForest.predict([input_vector])[0]]

def helper(dis):
    desc = description[description['Disease'] == dis]['Description']
    desc = " ".join([w for w in desc])

    pre = precautions[precautions['Disease'] == dis][['Precaution_1', 'Precaution_2', 'Precaution_3', 'Precaution_4']]
    pre = [col for col in pre.values]
    if len(pre) > 0:
        pre = pre[0]
    else:
        pre = []

    med_info = medicines_df[medicines_df['Disease'] == dis][['Medicine 1', 'Medicine 2', 'Medicine 3', 'Medicine 4', 'Medicine 5']]
    med_info = med_info.values.flatten()
    med_info = [m for m in med_info if pd.notna(m)]

    common_side_effects = []
    serious_side_effects = []
    for med in med_info:
        common = side_effects[side_effects['Medicine'] == med]['Common Side Effects']
        serious = side_effects[side_effects['Medicine'] == med]['Serious Side Effects']
        
        common = " | ".join(common.dropna().values)
        serious = " | ".join(serious.dropna().values)
        
        common_side_effects.append(f"{med}: {common}" if common else f"{med}: No common side effects listed")
        serious_side_effects.append(f"{med}: {serious}" if serious else f"{med}: No serious side effects listed")

    diet_list = diets[diets['Disease'] == dis]['Diet']
    diet_points = []
    
    for diet in diet_list:
        if isinstance(diet, str):
            diet = eval(diet)
        diet_points.extend(diet)

    wrkout = workout[workout['disease'] == dis]['workout']
    wrkout = wrkout.values.flatten().tolist()

    return desc, pre, med_info, common_side_effects, serious_side_effects, diet_points, wrkout


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/developer')
def developer():
    return render_template('developer.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        symptoms = request.form.get('symptoms')
        if not symptoms:
            return render_template('index.html')
            
        user_symptoms = [s.strip() for s in symptoms.split(',') if s.strip()]
        user_symptoms = [symptom.strip("[]' ") for symptom in user_symptoms]
        
        valid_symptoms = [s for s in user_symptoms if s in symptoms_dict]
        if not valid_symptoms:
            message = "Please enter valid symptoms from our list (e.g., itching, shivering)."
            return render_template('index.html', message=message)
            
        predicted_disease = get_predicted_value(valid_symptoms)
        desc, pre, med_info, common_side_effects, serious_side_effects, diet, wrkout = helper(predicted_disease)
        
        return render_template('index.html',
                               predicted_disease=predicted_disease,
                               dis_des=desc,
                               my_precautions=pre,
                               med_info=med_info,
                               common_side_effects=common_side_effects,
                               serious_side_effects=serious_side_effects,
                               my_diet=diet,
                               workout=wrkout)

@app.route('/chatbot', methods=['POST'])
def chatbot():
    import re
    data = request.get_json()
    message = data.get('message', '').lower()
    
    # Check for basic greetings
    greetings = ["hi", "hello", "hey", "help", "good morning", "good evening"]
    if any(message.strip() == g or message.strip().startswith(g + " ") for g in greetings):
        return jsonify({"response": "Hello! I am your AI Health Assistant. Please describe your symptoms (e.g., 'I have a headache and a fever') and I will help you identify the possible condition."})
    
    msg_no_punct = re.sub(r'[^\w\s]', '', message)
    
    valid_symptoms = []
    for symptom in symptoms_dict.keys():
        clean_symptom = symptom.replace('_', ' ').lower()
        clean_symptom = re.sub(r'[^\w\s]', '', clean_symptom)
        
        if clean_symptom and clean_symptom in msg_no_punct:
            valid_symptoms.append(symptom)
    
    # Keep support for comma separated explicit list
    comma_symptoms = [s.strip() for s in data.get('message', '').split(',') if s.strip()]
    comma_symptoms = [symptom.strip("[]' ") for symptom in comma_symptoms]
    for s in comma_symptoms:
        if s in symptoms_dict and s not in valid_symptoms:
            valid_symptoms.append(s)
            
    if len(valid_symptoms) == 0:
        return jsonify({"response": "I'm sorry, I couldn't identify specific symptoms from your message. Could you try describing them more simply, like 'I have a headache and a fever'?"})
        
    predicted_disease = get_predicted_value(valid_symptoms)
    desc, pre, _, _, _, _, _ = helper(predicted_disease)
    
    disclaimer = "<span style='color: #ffaa00;'>⚠️ <strong>Disclaimer:</strong> I am an AI, not a doctor. This prediction is for informational purposes only. Please consult a healthcare professional.</span>"
    
    friendly_response = f"{disclaimer}<br><br>Based on your symptoms ({', '.join([s.replace('_', ' ') for s in valid_symptoms])}), the predicted condition is <strong>{predicted_disease}</strong>.<br><br>{desc}"
    
    return jsonify({
        "disease": predicted_disease,
        "description": friendly_response,
        "precautions": list(pre)
    })

if __name__ == '__main__':
    app.run(debug=True)
