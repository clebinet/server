# app.py (Le fichier à mettre sur Render)
from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
JSON_FILE = "leaderboard.json"

# Initialisation du fichier local
if not os.path.exists(JSON_FILE):
    with open(JSON_FILE, "w") as f:
        json.dump([], f)

@app.route('/')
def home():
    return "Le serveur de parkour est en ligne !"

@app.route('/leaderboard', methods=['GET'])
def get_leaderboard():
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r") as f:
            scores = json.load(f)
    else:
        scores = []
    scores = sorted(scores, key=lambda x: x['niveau'], reverse=True)[:100]
    return jsonify(scores)

@app.route('/score', methods=['POST'])
def submit_score():
    data = request.json
    pseudo = data.get("pseudo", "Anonyme")
    niveau = data.get("niveau", 1)
    
    scores = []
    if os.path.exists(JSON_FILE):
        with open(JSON_FILE, "r") as f:
            try:
                scores = json.load(f)
            except:
                scores = []

    joueur_existe = False
    for s in scores:
        if s['pseudo'] == pseudo:
            joueur_existe = True
            if niveau > s['niveau']:
                s['niveau'] = niveau
            break
    if not joueur_existe:
        scores.append({"pseudo": pseudo, "niveau": niveau})
        
    with open(JSON_FILE, "w") as f:
        json.dump(scores, f, indent=4)
        
    return jsonify({"status": "success"})

if __name__ == '__main__':
    # Render attribue un port dynamiquement via une variable d'environnement
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)