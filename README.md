# Pojet Génie Logiciel - Chiffrement de César
Orianne Miazga - M2, 2026

Ce projet se propose de simuler l'expérience d'un chiffrement de César.
Le décalage s'effectue sur les lettres de l'alphabet uniquement (majuscules inclues).

## Installation et lancement

Dans un terminal à l'emplacement où vous voulez télécharger ce programme :
```bash
git clone https://github.com/oriannemia/gen_log_projet.git
cd gen_log_projet
python3 cesar.py	 # ou juste python selon votre environnement
```
Avec [`uv`](https://docs.astral.sh/uv/) pour la synchronisation des dépendances :
```bash
uv sync
uv run cesar.py
uv run pytest
```
Et pour générer la documentation :
```bash
uv run pdoc -d google cesar.py
uv run pdoc -d google cesar.py -o site
```

## Fichiers

- `cesar.py` - simulation d'un chiffrement de César
- `tests/` - dossier de tests avec pytest
