import pandas as pd
import polars as pl
import sys

print("=" * 50)
print("VERIFICATION DE L'ENVIRONNEMENT")
print("=" * 50)

print(f"Python version : {sys.version}")
print(f"Pandas version : {pd.__version__}")
print(f"Polars version : {pl.__version__}")

print("\nEnvironnement prêt !")

# Type 1 - NOMBRE (integer)
age = 29
# 'age' est le nom de la boîte, 29 est la valeur entière (int)
# Type 2 - TEXTE (string, toujours entre guillemets)
nom = "Abdelali El Gourari"
# Les guillemets délimitent le texte. "29" (texte) ≠ 29 (nombre)
# Type 3 - LISTE (collection ordonnée, modifiable)
notes = [15, 18, 12, 14]
# Crochets [] = liste. Index commence à 0 : notes[0] = 15, notes[1] = 18
# Type 4 - DICTIONNAIRE (clé-valeur, comme un formulaire)
etudiant = {
 "nom": "Ali Mouhou", # Clé "nom", valeur "Ali Mouhou"
 "age": 25, # Clé "age", valeur 25
 "notes": [15, 18, 12, 14] # Clé "notes", valeur = une liste
}
# Accès : etudiant["nom"] retourne "Ali Mouhou"
# Vérification
print(f"Type de 'age' : {type(age)}") # <class 'int'>
print(f"Type de 'nom' : {type(nom)}") # <class 'str'>
print(f"Type de 'notes' : {type(notes)}") # <class 'list'>
print(f"Type de 'etudiant' : {type(etudiant)}") # <class 'dict'>
# Accès aux données
print(f"\nPremière note : {notes[0]}") # Index 0 = premier élément
print(f"Nom de l'étudiant : {etudiant["nom"]}") 
#creation de donnee brute

# Liste de dictionnaires = structure typique des données tabulaires
donnees_brutes = [
 {"client_id": 1, "nom": "Alice", "achat": 150.0, "ville": "Paris"},
 {"client_id": 2, "nom": "Bob", "achat": 0.0, "ville": "Lyon"},
# 0 = problème
 {"client_id": 3, "nom": "Charlie", "achat": 230.5, "ville": None},
# None = donnée manquante
 {"client_id": 4, "nom": "Diana", "achat": -50.0, "ville": "Paris"},
# Négatif = erreur
 {"client_id": 5, "nom": "Eve", "achat": 89.0, "ville": "Marseille"},
]
# CRÉATION DU DATAFRAME (tableau de données)
# pd.DataFrame() convertit la liste de dict en tableau structuré
df = pd.DataFrame(donnees_brutes)
# EXPLORATION RAPIDE (indispensable en data)
print("=" * 50)
print("DONNÉES BRUTES")
print("=" * 50)
print(df) # Affiche le tableau complet
print(f"\nDimensions : {df.shape}") # shape = (nb_lignes, nb_colonnes)
# Résultat : (5, 4) = 5 clients, 4 colonnes
# DÉTECTION DES PROBLÈMES
print("\n" + "=" * 50)
print("ANALYSE DE QUALITÉ")
print("=" * 50)
# df.isnull() = tableau booléen (True si valeur manquante)
# .sum() compte les True par colonne
print(f"Valeurs manquantes :\n{df.isnull().sum()}")
# df.describe() = statistiques descriptives automatiques
print(f"\nStatistiques :\n{df.describe()}")

# NETTOYAGE DES DONNÉES (Data Cleaning)
# Étape 1 - Supprimer les achats négatifs (incohérents)
# df['achat'] sélectionne la colonne
# >= 0 crée un masque booléen (lignes à garder)
df_clean = df[df['achat'] >= 0].copy() # .copy() évite les warnings
# Explication : On garde uniquement les lignes où achat >= 0
# Étape 2 - Remplacer les valeurs manquantes
# .fillna() = "fill NA (Not Available)"
df_clean['ville'] = df_clean['ville'].fillna("Inconnue")
# Charlie avait ville=None, maintenant ville="Inconnue"
# Étape 3 - Créer une nouvelle colonne (feature engineering)
# Calcul du montant TTC (TVA 20%)
df_clean['achat_ttc'] = df_clean['achat'] * 1.20
# '*' multiplie chaque valeur de la colonne par 1.20
# RÉSULTAT FINAL
print("\n" + "=" * 50)
print("DONNÉES NETTOYÉES")
print("=" * 50)
print(df_clean)

# EXPORT (pour le module suivant)
# Parquet = format moderne, compressé, rapide (remplace CSV)
df_clean.to_parquet("clients_nettoyes.parquet", index=False)
# index=False = ne pas sauvegarder la colonne d'index (0,1,2,3)
print("\n Fichier sauvegardé : clients_nettoyes.parquet")