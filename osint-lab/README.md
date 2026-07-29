# OSINT Lab

Boîte à outils OSINT prête à l'emploi, exécutable entièrement dans **GitHub Codespaces** —
aucune installation locale requise.

## Démarrage

1. Sur la page GitHub du dépôt : bouton **Code → Codespaces → Create codespace on main**.
2. Codespaces construit l'environnement (Python 3.11) et installe automatiquement les
   dépendances (`postCreateCommand`) — comptez 1 à 2 minutes la première fois.
3. Ouvrez un notebook dans `notebooks/` (extension Jupyter déjà installée) ou un terminal
   pour utiliser la ligne de commande.

## Contenu

```
osint-lab/
├── .devcontainer/devcontainer.json   # config Codespaces
├── osintlab/                         # boîte à outils Python (utilisable en CLI ou en import)
│   ├── domain.py            # WHOIS, DNS, sous-domaines (crt.sh), géoloc IP
│   ├── email_username.py    # validité email, MX, Gravatar, présence de pseudonyme
│   ├── image_meta.py        # métadonnées EXIF et coordonnées GPS
│   ├── phone.py             # analyse de numéros (hors-ligne)
│   ├── report.py            # génération de rapport au gabarit du service
│   └── cli.py                # interface en ligne de commande
├── notebooks/                        # un notebook d'exercice par module
├── data/samples/                     # images d'exercice générées (aucune photo réelle)
└── tests/                            # tests unitaires de base
```

## Utilisation en ligne de commande

```bash
python -m osintlab.cli domain example.com
python -m osintlab.cli email test@example.com
python -m osintlab.cli username un_pseudo
python -m osintlab.cli phone "+32470123456" --region BE
python -m osintlab.cli image data/samples/exemple_avec_gps.jpg
```

## Cadre d'utilisation

- Ces outils n'exploitent que des sources et API publiques (WHOIS, DNS, journaux de
  certificats, Gravatar, pages publiques de plateformes).
- Ils sont conçus pour un usage professionnel dans un cadre légal : aucune fonction
  ne contourne une mesure de protection technique ni n'accède à des données privées.
- Les résultats sont indicatifs. Ils doivent être recoupés avant d'être retenus dans
  un rapport ou une conclusion.

## Ajouter des dépendances

Modifiez `requirements.txt`, puis dans le terminal du Codespace :

```bash
pip install -r requirements.txt
```

(Codespaces réexécute aussi cette commande automatiquement à chaque reconstruction
du conteneur.)

## Tests

```bash
python -m pytest tests/
```
