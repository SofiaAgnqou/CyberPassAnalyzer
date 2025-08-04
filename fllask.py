from flask import Flask, render_template, request
from projet import est_mot_de_passe_puissant, generer_mot_de_passe

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultat = ""
    score = 0
    mot_genere = ""

    if request.method == "POST":
        if "analyser" in request.form:
            mot = request.form.get("mot_de_passe", "")
            est_puissant, score, manquants = est_mot_de_passe_puissant(mot)
            if est_puissant:
                resultat = "✅ Mot de passe puissant"
            else:
                resultat = f"❌ Faible ({score}/5) — Critères manquants : {', '.join(manquants)}"

        elif "generer" in request.form:
            taille_str = request.form.get("taille", "14")
            try:
                taille = int(taille_str)
                if taille < 12:
                    taille = 12
            except ValueError:
                taille = 14
            mot_genere = generer_mot_de_passe(taille)

    return render_template("index.html", resultat=resultat, mot_genere=mot_genere)

if __name__ == "__main__":
    app.run(debug=True)
