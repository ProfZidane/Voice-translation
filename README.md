# Traducteur Vocal

Traduction vocale en temps réel avec détection automatique.

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
python voice_translator_offline.py
```

### Commandes
- `start` : Mode continu (parlez quand vous voulez)
- `lang fr` : Traduire vers français
- `lang en` : Traduire vers anglais  
- `lang zh` : Traduire vers chinois
- `quit` : Quitter

## Fonctionnement
1. `lang fr` → définit la langue cible
2. `start` → mode continu activé
3. Parlez → détection automatique + traduction + synthèse vocale
4. Ctrl+C → arrêt

## Langues supportées
- `fr`, `en`, `zh`, `es`, `de`, `it`, `pt`, `ru`, `ja`, `ko`