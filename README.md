# motskindle

Listes de vocabulaire envoyées automatiquement vers Ankiviewer (KOReader) sur Kindle.

| Fichier | Rôle |
|---|---|
| `mots-anglais.json`, `cartes-a.json`, `cartes-b.json`, `cartes-c.json` | Les listes lues par les Kindle (créées automatiquement) |
| `mots.py`, `cartes.py` | Préparent ces listes à partir de la page de vocabulaire |
| `2-mots-nadir.lua` | À copier dans `koreader/patches/` : range les mots dans Ankiviewer |

Une tâche planifiée met les listes à jour deux fois par jour. Ne pas modifier les fichiers `.json` à la main.
