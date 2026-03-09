import pandas as pd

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



#nettoyage des donnees=>preparer les donnees a etre prets pour les enrainer avec des models

# Importation
import polars as pl # Polars = concurrent moderne de pandas, écrit en Rust
# Mêmes données brutes
donnees_brutes = [
{"client_id": 1, "nom": "Alice", "achat": 150.0, "ville": "Paris"},
{"client_id": 2, "nom": "Bob", "achat": 0.0, "ville": "Lyon"},
{"client_id": 3, "nom": "Charlie", "achat": 230.5, "ville": None},
{"client_id": 4, "nom": "Diana", "achat": -50.0, "ville": "Paris"},
{"client_id": 5, "nom": "Eve", "achat": 89.0, "ville": "Marseille"},
]
# CRÉATION DU DATAFRAME POLARS
# pl.DataFrame = même concept, implémentation différente
df = pl.DataFrame(donnees_brutes)
# SYNTAXE POLARS - Méthodes enchaînées (fluent API)
# L'avantage : Polars optimise l'exécution automatiquement
df_clean = (
df
# Filtrage (même logique que pandas)
.filter(pl.col("achat") >= 0) # pl.col() sélectionne une colonne
# Remplacement des nulls
.with_columns(
pl.col("ville").fill_null("Inconnue")
# with_columns = ajoute/modifie colonnes
)
# Création de la colonne TTC
.with_columns(
(pl.col("achat") * 1.20).alias("achat_ttc")
# .alias() nomme la nouvelle colonne
)
)
# AFFICHAGE
print("Résultat avec Polars :")
print(df_clean)
# Export identique
df_clean.write_parquet("clients_nettoyes_polars.parquet")
print("\n Export Polars réussi")