
# MarketPulse : cahier des charges

## 1. Équipe
| Membre | GitHub | Rôle |
|---|---|---|
| Lancelot Watelle (référent) | LancelotWA | Cadrage, socle, documentation, remise |
| Clément Darmon | cda1712 | Acquisition et qualité des données |
| Chloé Choueiry | chloechoueiry | Calculs financiers et intégration continue |
| Sofiane Ben Taleb | gamween | Dashboard Dash |

- Groupe IF3, équipe 04
- Dépôt : https://github.com/LancelotWA/esilv-marketpulse-if3-t04
- Statut : instruments validés par l'instructeur le 10/12/2026
- Remise : 30/12/2026

## 2. Question financière
Sur un an, valait-il mieux investir dans l'avionneur ou dans le motoriste, et ont-ils battu le CAC 40 ?

Airbus conçoit et assemble des avions. Safran fabrique des moteurs, notamment via CFM International avec GE Aerospace, et tire une part importante de ses revenus de leur maintenance. Les deux dépendent du trafic aérien, mais avec des modèles économiques différents.

Le CAC 40 sert de référence car les deux actions en font partie et sont cotées sur le même marché, dans la même devise. L'écart à l'indice montre si leur performance vient de l'aéronautique ou du marché en général.

Public visé : un investisseur ou un analyste qui compare deux valeurs de l'aéronautique cotées à Paris.

## 3. Instruments
| Rôle | Ticker Yahoo | Place de cotation | Unité | Lien avec l'indice |
|---|---|---|---|---|
| Indice : CAC 40 | ^FCHI | Euronext Paris | points | référence |
| Instrument A : Airbus | AIR.PA | Euronext Paris | EUR | membre du CAC 40 |
| Instrument B : Safran | SAF.PA | Euronext Paris | EUR | membre du CAC 40 |

Disponibilité vérifiée le 28/12/2026 : 256 séances par série, du 29/12/2025 au 28/12/2026, sans valeur manquante.

## 4. Données et hypothèses
- Source : Yahoo Finance, via la bibliothèque yfinance.
- Période : un an glissant. Fréquence : quotidienne.
- Prix retenu : clôture ajustée des divisions d'actions, sans les dividendes. Le CAC 40 suivi ici est un indice de prix, la comparaison est donc cohérente.
- Limite : le gain réel d'un actionnaire est sous-estimé, car les dividendes ne sont pas comptés.
- Dates : seules les dates communes aux trois séries sont gardées. Aucune valeur manquante n'est inventée.
- Séance en cours : la dernière valeur est le prix du moment, pas encore la clôture.
- Chargement : les données sont téléchargées au démarrage de l'application.

## 5. KPI et graphiques
- Performance cumulée de chaque série, en %.
- Écart de chaque action face au CAC 40, en points de pourcentage.
- Rendements quotidiens.
- Graphique des trois courbes en base 100.
- Interaction : choix de la période (1, 3, 6 ou 12 mois), qui recalcule tous les résultats.
- Message clair si les données sont absentes ou incomplètes.

```
+--------------------------------------------------+
| MarketPulse : Airbus et Safran face au CAC 40    |
| Source | période | fréquence                     |
| Période : ( ) 1 mois ( ) 3 ( ) 6 (x) 12          |
| [ Airbus % ]   [ Safran % ]   [ CAC 40 % ]       |
| [ écart / CAC 40 ]  [ écart / CAC 40 ]           |
| Graphique : trois courbes en base 100            |
| Graphique : rendements quotidiens                |
+--------------------------------------------------+
```

## 6. Backlog
Les critères d'acceptation sont dans les [Issues](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/issues).

| Issue | Développeur | Reviewer | Suivi |
|---|---|---|---|
| #1 Cahier des charges | Lancelot | Clément | PR [#11](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/11) |
| #2 Socle et contrat entre modules | Lancelot | Chloé | PR [#12](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/12) |
| #3 Intégration continue | Chloé | Sofiane | PR [#14](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/14) |
| #4 Données | Clément | Lancelot | PR [#13](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/13) |
| #5 Calculs financiers | Chloé | Clément | PR [#15](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/15) |
| #6 Dashboard | Sofiane | Chloé | PR [#16](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/16) |
| #7 Données réelles et erreurs | Sofiane | Lancelot | PR [#18](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/18) |
| #8 README et script de lancement | Lancelot | Sofiane | PR [#17](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/pull/17) |
| #9 Vérification sur un clone propre | Clément | Chloé | [Issue #9](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/issues/9) |
| #10 Version de remise | Lancelot | Clément | [Issue #10](https://github.com/LancelotWA/esilv-marketpulse-if3-t04/issues/10) |

## 7. Lancement et tests
Architecture :
- `src/data` : acquisition et nettoyage des prix
- `src/analytics` : calculs financiers
- `src/app` : dashboard Dash
- `tests` : tests avec données synthétiques
- `scripts` : lancement de l'application et création des données de test

Python 3.12, dans un environnement virtuel.

- Installation : `pip install -r requirements.txt`
- Application : `bash scripts/run.sh` sous Linux, `python -m src.app.dashboard` sous Windows
- Tests : `pytest -q`
- Qualité : `ruff check .` et `ruff format --check .`

Les étapes détaillées sont dans le [README](../README.md).

## 8. Risques et exclusions
- Yahoo Finance peut être indisponible ou limiter les requêtes : l'application affiche alors une erreur claire.
- Les tests utilisent des données synthétiques, jamais présentées comme des données réelles.
- Hors périmètre : Bloomberg, déploiement en ligne, conteneurs, conseil en investissement.