# MarketPulse : Airbus et Safran face au CAC 40

[![CI](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/actions/workflows/ci.yml)

Projet final ESILV A4, groupe IF3, équipe 04. Version de remise : [v1.0.0](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/releases).

Sur un an, valait-il mieux investir dans l'avionneur ou dans le motoriste, et ont-ils battu le CAC 40 ? MarketPulse télécharge les cours des trois séries, les met sur les mêmes dates et les compare dans un dashboard.

Le choix des instruments et le découpage du travail sont expliqués dans le [cahier des charges](docs/PROJECT_SCOPE.md).

## Ce que montre le dashboard

- la performance d'Airbus, de Safran et du CAC 40 ;
- l'écart de chaque action face au CAC 40 ;
- les trois courbes en base 100 et les rendements quotidiens ;
- un choix de période (1, 3, 6 ou 12 mois) qui recalcule tous les résultats.

## Installation

Il faut Git, Python 3.12 et une connexion internet. Aucun compte ni clé d'API n'est nécessaire.

### Linux et Codespaces

```bash
git clone https://github.com/LancelotWA/esilv-marketpulse-if3-t04.git
cd esilv-marketpulse-if3-t04
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Sous Ubuntu ou Debian, si la création de l'environnement échoue, lancer `sudo apt update` puis `sudo apt install python3.12-venv`, et recréer l'environnement.

### Windows (PowerShell)

```powershell
git clone https://github.com/LancelotWA/esilv-marketpulse-if3-t04.git
cd esilv-marketpulse-if3-t04
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process Bypass -Force
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

`Set-ExecutionPolicy` autorise l'activation de l'environnement dans ce terminal seulement.

## Lancement

Avec l'environnement activé :

| Système | Commande |
|---|---|
| Linux et Codespaces | `bash scripts/run.sh` |
| Windows | `python -m src.app.dashboard` |

Ouvrir ensuite http://127.0.0.1:8050. Dans Codespaces, ouvrir le port 8050 depuis l'onglet « Ports ». `Ctrl+C` arrête l'application.

## Tests

```bash
ruff check .
ruff format --check .
pytest -q
```

Les tests n'ont pas besoin d'internet : ils utilisent `tests/fixtures/sample_prices.csv`, un fichier de prix synthétiques créé par `scripts/make_fixture.py`. Ces prix ne sont pas de vraies cotations et le dashboard ne les affiche jamais par défaut.

GitHub Actions lance les mêmes vérifications sous Linux à chaque Pull Request.

## Données

| Série | Ticker | Unité |
|---|---|---|
| Airbus | `AIR.PA` | EUR |
| Safran | `SAF.PA` | EUR |
| CAC 40 | `^FCHI` | points |

- **Source :** Yahoo Finance, avec la bibliothèque `yfinance`.
- **Période :** un an glissant, un prix par séance.
- **Prix retenu :** la clôture (`Close`), ajustée des divisions d'actions mais pas des dividendes.
- **Nettoyage :** seules les dates communes aux trois séries sont gardées. Aucune valeur manquante n'est remplacée.

## Calculs

`P(t)` est le prix à la date `t` et `P(0)` le premier prix de la période choisie.

| Mesure | Formule |
|---|---|
| Rendement quotidien | `P(t) / P(t-1) - 1` |
| Performance cumulée | `P(t) / P(0) - 1` |
| Base 100 | `100 × P(t) / P(0)` |
| Écart à l'indice | performance de l'action - performance du CAC 40 |

Les calculs sont faits en décimal (0,05 pour 5 %). Le dashboard affiche les performances en % et les écarts en points de pourcentage. La première date n'a pas de rendement quotidien, elle est donc retirée de cette série.

## Limites connues

- Les dividendes ne sont pas comptés : le gain réel d'un actionnaire est sous-estimé.
- Pendant la séance, la dernière valeur est le prix du moment et pas encore la clôture.
- Les données sont chargées au démarrage. Il faut relancer l'application pour les actualiser.
- Yahoo Finance peut être indisponible ou limiter les requêtes. L'application affiche alors un message d'erreur, sans données de remplacement.
- Les performances passées ne prédisent pas les suivantes. Ce projet n'est pas un conseil en investissement.

## Organisation du code

```
src/config.py       tickers du projet
src/data/           téléchargement et nettoyage des prix
src/analytics/      calculs financiers
src/app/            dashboard Dash
tests/              tests et données synthétiques
scripts/            lancement et création des données de test
docs/               cahier des charges
.github/workflows/  intégration continue
```

## Équipe

| Membre | GitHub | Rôle |
|---|---|---|
| Lancelot Watelle (référent) | [LancelotWA](https://github.com/LancelotWA) | Cadrage, socle, documentation, remise |
| Clément Darmon | [cda1712](https://github.com/cda1712) | Acquisition et qualité des données |
| Chloé Choueiry | [chloechoueiry](https://github.com/chloechoueiry) | Calculs financiers et intégration continue |
| Sofiane Ben Taleb | [gamween](https://github.com/gamween) | Dashboard Dash |

Chaque tâche suit le même chemin : une [Issue](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/issues), une branche, une [Pull Request](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pulls?q=is%3Apr), la revue d'un autre membre, puis la fusion dans `main`.

### Contributions

| Membre | Développement | Revues |
|---|---|---|
| Lancelot | [#11](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/11) cahier des charges, [#12](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/12) socle, [#17](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/17) README et lancement | [#13](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/13#pullrequestreview-6543516573) données, [#18](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/18#pullrequestreview-6559853453) données réelles et erreurs |
| Clément | [#13](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/13) données | [#11](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/11#pullrequestreview-6543226292) cahier des charges, [#15](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/15#pullrequestreview-6548375427) calculs |
| Chloé | [#14](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/14) intégration continue, [#15](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/15) calculs | [#12](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/12#pullrequestreview-6542243983) socle, [#16](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/16#pullrequestreview-6559150945) dashboard |
| Sofiane | [#16](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/16) dashboard, [#18](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/18) données réelles et erreurs | [#14](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/14#pullrequestreview-6550982322) intégration continue, [#17](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/17#pullrequestreview-6559731476) README et lancement |
