# Alexandrie — Framework d'Orchestration & Mémoire Persistante pour LLM

**Alexandrie** est une architecture légère et déterministe conçue pour piloter le développement logiciel assisté par IA dans **VS Code**, en éliminant la perte de contexte et la répétition des erreurs entre les sessions.

## Architecture & Flux de travail

```text
+-------------------------------------------------------------------+

|  LLM Agnostique (Google Gemini / Claude / GPT)  <-->   VS Code    |
+---------------------------------+---------------------------------+
                                  |
                  1. Lecture de l'etat & des regles
                                  v
+-------------------------------------------------------------------+

|  Cadrage.txt (Regles metier)  +  Save.txt (Checkpoint de session)  |
|  registre.db (Etat des apps)  +  erreurs.db (Memoire d'incidents) |
+---------------------------------+---------------------------------+
                                  |
                  2. Execution via interface unique
                                  v
+-------------------------------------------------------------------+

|  patcher.py (Single-Interface Provisioning)                       |
|  -> Creation d'arborescences, CSV, migrations SQL, code Python    |
+-------------------------------------------------------------------+
```

## Principes clés

1. **Indépendance vis-à-vis du modèle (Model-Agnostic)** : L'état du projet vit hors du LLM (fichiers texte et bases **SQLite** locales). Il est possible de démarrer une fonctionnalité avec **Google IA (Gemini)**, puis de basculer vers **Claude** ou **GPT** en cours de route via le fichier `Save.txt` sans perte de contexte.
2. **Interface unique de provisionnement (`patcher.py`)** : Toutes les opérations matérielles (création de dossiers, génération de fichiers `.csv`, initialisation de tables `.sql`, écriture de scripts `.py`) transitent par un point d'entrée unique et reproductible.
3. **Boucle d'auto-correction (`erreurs.db`)** : Chaque incident technique et sa résolution sont journalisés en SQLite afin d'empêcher les régressions sur les sessions suivantes.
4. **Souveraineté des données** : Aucune dépendance cloud obligatoire pour le stockage de l'état ; tout fonctionne nativement avec Python standard et SQLite.

## Démarrage rapide

```bash
python init_alexandrie_template.py
```
Ce script génère un environnement vierge prêt à l'emploi (`Cadrage.txt`, `Save.txt`, `registre.db`, `erreurs.db` et `patcher.py`).
