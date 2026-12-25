# Configuration de l'application (Streamlit)

import streamlit as st
#set_page_config() : Définit le titre de la page et l'icône.

#title() : Affiche le titre principal de l'application.

st.set_page_config(page_title="Sac à Dos", page_icon="🎒")
st.title("🎒 Problème du Sac à Dos")

# Choix du mode : selectbox
mode = st.selectbox("Choisissez le type de sac à dos :",
                    ["0/1", "Fractionnaire"])

# Entrée des données
capacite = st.number_input("Capacité maximale du sac",
                           min_value=1.0,
                           value=50.0,
                           step=1.0)

st.write("### Entrez les objets (poids et valeur)")
nb_objets = st.number_input("Nombre d'objets", min_value=1, value=3)
#definition des tableaux pour stocker les poids et les valeursdes objets
poids = []
valeurs = []

for i in range(int(nb_objets)):
    #creation des deux colonnes pour afficher les poids et les valeurs des objets
    col1, col2 = st.columns(2)
    if mode == "Fractionnaire":
        with col1:
            p = st.number_input(f"Poids de l'objet {i+1}",
                                key=f"poids_{i}",
                                min_value=0.0,
                                step=0.1)
            poids.append(p)
        with col2:
            v = st.number_input(f"Valeur de l'objet {i+1}",
                                key=f"valeur_{i}",
                                min_value=0.0,
                                step=0.1)
            valeurs.append(v)
    else:
        with col1:
            p = st.number_input(f"Poids de l'objet {i+1}",
                                key=f"poids_{i}",
                                min_value=1)
            poids.append(p)
        with col2:
            v = st.number_input(f"Valeur de l'objet {i+1}",
                                key=f"valeur_{i}",
                                min_value=1)
            valeurs.append(v)


# Algorithme sac à dos 0/1
def knapsack_01(valeurs, poids, capacite):
    n = len(valeurs)
    capacite = int(capacite)
    # Syntaxe Générale : [[valeur_initiale] * largeur for _ #in range(hauteur)]
    #NL= n + 1, NC = capacite + 1
    dp = [[0] * (capacite + 1) for _ in range(n + 1)]

    # Remplissage du tableau dp
    #n est le nombre total d'objets.
    #capacite est la capacité maximale du sac.
    #dp[i][w] est la valeur maximale atteignable en utilisant les i premiers objets et une capacité maximale de w.
    for i in range(1, n + 1):
        #w représente les différentes capacités possibles du sac, de 0 à la capacité maximale.
        for w in range(capacite + 1):
            #On vérifie si l'objet i-1 peut entrer dans le sac avec la capacité w.
            #i-1 est utilisé car les listes en Python sont indexées à partir de 0, mais notre boucle commence à 1.
            # Choix entre inclure ou exclure l'objet
            # si le poids de lobjet est inferieur ou egal a la capacite maximale du sac on peut l'inclure
            if poids[i - 1] <= w:
                #w - int(poids[i - 1]) :la capacité qui reste après avoir ajouté cet objet
                # valeurs[i - 1] : la valeur de l'objet en cours
                #Valeur totale : valeurs[i - 1] + dp[i - 1][w - int(poids[i - 1])]
                dp[i][w] = max(
                    valeurs[i - 1] + dp[i - 1][w - int(poids[i - 1])],
                    dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # Récupérer les objets sélectionnés
    w = capacite
    objets_selectionnes = []
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            objets_selectionnes.append(i - 1)
            w -= int(poids[i - 1])

    return dp[n][capacite], objets_selectionnes[::-1]


# Algorithme sac à dos fractionnaire
def knapsack_fractionnaire(valeurs, poids, capacite):
    # Création des objets avec leur ratio valeur/poids
    #zip() : combine les deux listes valeurs et poids en une seule tuple
    #enumerate() : ajoute un compteur à chaque element produit par zip()

    objets = [{
        "valeur": v,
        "poids": p,
        "index": i,
        "ratio": v / p if p != 0 else 0
    } for i, (v, p) in enumerate(zip(valeurs, poids))]
    objets.sort(key=lambda x: x["ratio"], reverse=True)
    # exemple typique :{"valeur": 60, "poids": 10, "index": 0, "ratio": 6}
    poids_total = 0
    valeur_totale = 0
    objets_selectionnes = []
    #Inclusion des objets
    for obj in objets:
        #Cas où l'objet entier peut être pris
        #  On ajoute son poids et sa valeur totale.
        #  On note qu'on a pris 100% de cet objet (fraction = 1)
        if poids_total + obj["poids"] <= capacite:
            poids_total += obj["poids"]
            valeur_totale += obj["valeur"]
            objets_selectionnes.append({"objet": obj["index"], "fraction": 1})
    # Cas où l'objet ne peut pas entrer entièrement :
    # On calcule la fraction possible.
    # On ajoute cette fraction de valeur et termine l'algorithme car le sac est maintenant plein.
        else:
            fraction = (capacite - poids_total) / obj["poids"]
            valeur_totale += obj["valeur"] * fraction
            objets_selectionnes.append({
                "objet": obj["index"],
                "fraction": fraction
            })
            break

    return valeur_totale, objets_selectionnes


# Résolution
if st.button("🔍 Résoudre"):
    if mode == "0/1":
        valeur_max, objets = knapsack_01(valeurs, poids, capacite)
        st.success(f"Valeur maximale possible : {valeur_max}")
        st.write("Objets sélectionnés :")
        for i in objets:
            st.write(
                f"- Objet {i+1} : poids = {poids[i]}, valeur = {valeurs[i]}")
    else:
        valeur_max, objets = knapsack_fractionnaire(valeurs, poids, capacite)
        st.success(f"Valeur maximale possible : {valeur_max:.2f}")
        st.write("Objets sélectionnés (fraction) :")
        for obj in objets:
            i = obj["objet"]
            pourcentage = obj['fraction'] * 100
            poids_fractionnaire = obj['fraction'] * poids[i]
            st.write(
                f"- Objet {i+1} : poids total = {poids[i]}, valeur = {valeurs[i]}, poids pris = {poids_fractionnaire:.2f}, pourcentage pris = {pourcentage:.1f}%"
            )
