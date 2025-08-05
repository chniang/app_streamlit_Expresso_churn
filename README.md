# Expresso Churn Prediction

## Description du projet

Ce projet consiste à prédire le churn (désabonnement) des clients d'Expresso, une société africaine de télécommunications opérant principalement en Mauritanie et au Sénégal. 

Le jeu de données utilisé contient des informations comportementales de 2,5 millions de clients, avec plus de 15 variables, permettant d’évaluer la probabilité qu’un client se désabonne.

---

## Jeu de données

- **Nom :** Expresso churn dataset  
- **Description :** Caractéristiques comportementales des clients Expresso  
- **Taille :** 2,5 millions de clients  
- **Variables :** Plus de 15 variables comportementales  
- **Lien vers les données :**  
  ![Lien dataset](https://i.imgur.com/OQKLgVy.png) *(Image représentant le lien)*

---

## Instructions et étapes réalisées

1. Installer les paquets nécessaires via `pip install -r requirements.txt`.
2. Importer les données et effectuer une exploration initiale.
3. Afficher des informations générales sur le jeu de données.
4. Générer un rapport de profilage avec pandas profiling pour analyser le dataset.
5. Traiter les valeurs manquantes et corrompues.
6. Supprimer les doublons s'ils existent.
7. Gérer les valeurs aberrantes.
8. Encoder les variables catégorielles.
9. Entraîner et tester un classificateur d’apprentissage automatique basé sur les analyses.
10. Créer une application simplifiée en local avec Streamlit.
11. Ajouter des champs de saisie pour les caractéristiques clients et un bouton de prédiction.
12. Importer le modèle ML dans l’application Streamlit et effectuer des prédictions.

---

## Remarques

- L’application doit être lancée localement en utilisant la commande suivante dans votre terminal :  
  ```bash
  streamlit run app.py
