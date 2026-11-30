<div align="center">

# 📅 Planification d'un projet logiciel

**Planning complet d'un projet logiciel (« version zéro ») réalisé dans Microsoft Project**<br>
WBS · Durées · Dépendances FD/DD/FF/DF · Chemin critique · Ressources · Coûts

![Microsoft Project](https://img.shields.io/badge/Microsoft_Project-217346?logo=microsoft&logoColor=white)
![WBS](https://img.shields.io/badge/WBS-3_niveaux-1f3a68)
![Durée](https://img.shields.io/badge/durée-283_jours-dc3c3d)
![Coût](https://img.shields.io/badge/coût-6_651_800_DA-257de0)
![Python](https://img.shields.io/badge/Python-graphiques-3776AB?logo=python&logoColor=white)

</div>

---

Projet du module de **Gestion de projet** (Master Génie Logiciel, USTHB). Le planning est construit **pas à pas** : chaque étape correspond à un commit, et l'historique Git retrace toute sa construction.

## 📊 En chiffres

<table>
<tr>
<td align="center"><b>283</b><br>jours ouvrés</td>
<td align="center"><b>3 janv. 2027</b><br>→ <b>7 févr. 2028</b></td>
<td align="center"><b>6 651 800 DA</b><br>coût total</td>
<td align="center"><b>663</b><br>jours-homme</td>
<td align="center"><b>6 · 15 · 25 · 5</b><br>phases · sous-phases · tâches · jalons</td>
<td align="center"><b>7</b><br>équipes</td>
</tr>
</table>

## 🗓️ Diagramme de Gantt

![Diagramme de Gantt du projet](docs/gantt.png)

En **rouge**, les tâches du chemin critique ; en **bleu**, les tâches qui ont de la marge. Chaque barre indique l'équipe affectée et son taux d'affectation. Le graphique est généré à partir des données exportées du fichier `.mpp` (voir [Reproduire les graphiques](#️-reproduire-les-graphiques)).

## 📑 Sommaire

1. [Calendrier](#-calendrier)
2. [Structure de découpage (WBS)](#-structure-de-découpage-wbs)
3. [Dépendances](#-dépendances)
4. [Chemin critique et marges](#-chemin-critique-et-marges)
5. [Ressources et coûts](#-ressources-et-coûts)
6. [Surcharge volontaire](#️-surcharge-volontaire)
7. [Hypothèses et limites](#-hypothèses-et-limites)
8. [Contenu du dépôt](#-contenu-du-dépôt)

## 📆 Calendrier

Un calendrier de base **« Calendrier Algerien »** est appliqué au projet **et à chaque ressource** :

| Paramètre | Valeur |
|---|---|
| Semaine de travail | **dimanche → jeudi** (vendredi et samedi chômés) |
| Horaires | 8h00–12h00, 13h00–17h00 (8 h/jour, 40 h/semaine) |
| Jours fériés | 1er janvier, Yennayer (12 janv.), 1er mai, 5 juillet, 1er novembre, en **exceptions annuelles** sur 2027–2029 |

## 🧱 Structure de découpage (WBS)

Six phases, chacune découpée en sous-phases, puis en tâches. Les cinq **jalons** (◆, durée 0) sont placés dans les sous-phases, au même niveau que les tâches.

| Phase | Sous-phases | Durée | Dates | Coût |
|---|---|---:|---|---:|
| **1. Planification du projet** | Analyse du besoin · Élaboration du planning | 160 j | janv. → août 2027 | 1 440 000 DA |
| **2. Conception** | Analyse et architecture · Conception détaillée · Dossier de conception | 160 j | janv. → août 2027 | 3 328 000 DA |
| **3. Installation des outils** | Approvisionnement · Mise en service | 90 j | août → déc. 2027 | 671 000 DA |
| **4. Étude de faisabilité** | Analyse technique · Validation | 43 j | août → oct. 2027 | 528 800 DA |
| **5. Déploiement du logiciel** | Préparation · Mise en place de la version zéro | 23 j | oct. → nov. 2027 | 356 000 DA |
| **6. Contrôle de qualité logiciel** | Tests · Évaluation | 33 j | déc. 2027 → févr. 2028 | 328 000 DA |

<details>
<summary><b>Voir la WBS complète (52 lignes)</b></summary>

```
1  Projet LOGICIEL
1.1    Planification du projet
1.1.1      Analyse du besoin
1.1.1.1        ◆ Début du projet
1.1.1.2        Analyse du cahier des charges et découpage
1.1.1.3        Estimation des durées et des ressources
1.1.2      Élaboration du planning
1.1.2.1        Élaboration du planning prévisionnel (PERT, Gantt)
1.1.2.2        Ajustement et validation du planning d'exécution final
1.1.2.3        ◆ Planning d'exécution final livré
1.2    Conception
1.2.1      Analyse et architecture
1.2.1.1        Analyse des besoins et spécifications
1.2.1.2        Conception de l'architecture logicielle
1.2.2      Conception détaillée
1.2.2.1        Conception détaillée des modules
1.2.2.2        Conception de la base de données
1.2.3      Dossier de conception
1.2.3.1        Rédaction du dossier de conception
1.2.3.2        Revue interne et remise au client
1.2.3.3        ◆ Dossier de conception approuvé par le client
1.3    Installation des outils
1.3.1      Approvisionnement
1.3.1.1        Recensement des besoins et choix des outils
1.3.1.2        Consultation des fournisseurs et commande
1.3.1.3        Réception des licences et du matériel
1.3.2      Mise en service
1.3.2.1        Installation des postes et des serveurs
1.3.2.2        Configuration des outils (IDE, Git, base de données)
1.4    Étude de faisabilité
1.4.1      Analyse technique
1.4.1.1        Identification des risques techniques
1.4.1.2        Évaluation des solutions techniques
1.4.2      Validation
1.4.2.1        Prototype de validation
1.4.2.2        Rapport de faisabilité
1.4.2.3        ◆ Résultats de faisabilité disponibles
1.5    Déploiement du logiciel
1.5.1      Préparation
1.5.1.1        Étude du dossier de conception
1.5.1.2        Plan de déploiement
1.5.2      Mise en place de la version zéro
1.5.2.1        Réalisation et installation de la version zéro
1.5.2.2        Vérification de la mise en place
1.6    Contrôle de qualité logiciel
1.6.1      Tests
1.6.1.1        Tests de performance
1.6.1.2        Suivi de l'exploitabilité du logiciel
1.6.2      Évaluation
1.6.2.1        Analyse des résultats
1.6.2.2        Rapport qualité final
1.6.2.3        ◆ Version zéro livrée
```

</details>

## 🔗 Dépendances

Le planning utilise **les quatre types de liens** de Microsoft Project :

| Type | Nombre | Exemple dans le projet | Justification |
|---|:---:|---|---|
| **FD** fin → début | 34 | Rédaction du dossier ← Modules **et** Base de données | Le dossier attend la fin des deux conceptions |
| **DD** début → début | 1 | Identification des risques ← Recensement des outils | La faisabilité démarre **en même temps** que l'installation des outils |
| **FF** fin → fin | 1 | Base de données ← Modules | Les deux conceptions sont **livrées ensemble** |
| **DF** début → fin | 1 | Planning final livré ← Recensement des outils | Le planning est livré **juste à temps**, au démarrage de l'installation |

Le jalon « Planning d'exécution final livré » précède aussi la commande aux fournisseurs (FD). Il commande donc une vraie tâche, ce qui évite une marge artificielle sur toute la phase de planification.

**Vue d'ensemble des phases :**

```mermaid
flowchart LR
    D((Début)) --> C[2. Conception]
    D --> P[1. Planification]
    C -->|FD| I[3. Installation<br>des outils]
    I -.->|DD| F[4. Étude de<br>faisabilité]
    I -.->|DF| P
    F -->|FD| DEP[5. Déploiement]
    C -->|FD| DEP
    I -->|FD| Q[6. Contrôle<br>qualité]
    DEP -->|FD| Q
    Q --> V((Version<br>zéro))

    classDef crit fill:#dc3c3d,stroke:#dc3c3d,color:#fff
    classDef marge fill:#257de0,stroke:#257de0,color:#fff
    class D,C,I,Q,V crit
    class P,F,DEP marge
```

## 🎯 Chemin critique et marges

> **Début → Analyse des besoins → Architecture → Base de données → Rédaction du dossier → Revue client → ◆ Dossier approuvé → Recensement → Commande → Réception → Installation des postes → Configuration des outils → Tests de performance → Suivi d'exploitabilité → Analyse des résultats → Rapport qualité → ◆ Version zéro livrée**

20 + 20 + 60 + 20 + 40 + 20 + 20 + 20 + 10 + 20 + 8 + 10 + 10 + 5 = **283 jours**

| Tâches non critiques | Marge totale | Pourquoi |
|---|---:|---|
| Planification (1.1.1.2 → 1.1.2.2) | 60 j | Se déroule en parallèle de la conception |
| ◆ Planning d'exécution final livré | 20 j | Doit seulement précéder la commande aux fournisseurs |
| Conception détaillée des modules | 20 j | 40 j à 200 %, contre 60 j pour la base de données en parallèle |
| Étude de faisabilité et Déploiement | 24 j | 66 j au total, en parallèle des 90 j de l'installation des outils |

## 👥 Ressources et coûts

| Ressource | Capacité | Taux standard | Heures sup. | Coût/util. | Allocation | Travail | Coût |
|---|:---:|---:|---:|---:|:---:|---:|---:|
| Chef de projet | 100 % | 1 500 DA/h | 2 250 DA/h | — | Proportionnelle | 160 j-h | 1 920 000 DA |
| Analystes | 200 % | 1 100 DA/h | 1 650 DA/h | — | Proportionnelle | 71 j-h | 624 800 DA |
| Équipe de conception | 200 % | 1 200 DA/h | 1 800 DA/h | — | Proportionnelle | 260 j-h | **2 496 000 DA** |
| Service achats | 100 % | 700 DA/h | 1 050 DA/h | — | Proportionnelle | 60 j-h | 336 000 DA |
| Équipe infrastructure | 200 % | 1 000 DA/h | 1 500 DA/h | 5 000 DA | Début | 40 j-h | 335 000 DA |
| Développeurs | 300 % | 1 100 DA/h | 1 650 DA/h | — | Proportionnelle | 55 j-h | 484 000 DA |
| Équipe qualité | 200 % | 1 000 DA/h | 1 500 DA/h | — | Proportionnelle | 57 j-h | 456 000 DA |
| **Total** | | | | | | **663 j-h** | **6 651 800 DA** |

- **Taux heures sup.** : taux standard + 50 %, la majoration minimale du code du travail algérien.
- **Coût/utilisation** : 5 000 DA de frais de déplacement à chaque intervention de l'équipe infrastructure, comptés au **début** de l'affectation.
- Les taux sont des **hypothèses** réalistes pour le marché algérien (charges comprises).

## ⚠️ Surcharge volontaire

![Charge de l'équipe de conception](docs/surcharge-conception.png)

Comme demandé pour la présentation, le planning contient **une surcharge laissée volontairement**. Les tâches *Conception détaillée des modules* (200 %) et *Conception de la base de données* (100 %) se déroulent en parallèle du **1er mars au 25 avril 2027**. L'équipe de conception est donc demandée à **300 %**, alors qu'elle n'a que **2 personnes (200 %)**.

C'est la **seule** ressource surchargée du projet. La surcharge sera **analysée et corrigée en direct** lors de la présentation.

## 🧭 Hypothèses et limites

- **Estimation en charge (jours-homme).** Les durées sont calculées à partir du travail : Durée = Travail ÷ Unités (tâches à capacité fixe). Une tâche de 40 j-h dure 20 jours avec 2 personnes. Ce modèle suppose que le travail se partage parfaitement ; en réalité, la coordination limite ce gain (loi de Brooks).
- **Fêtes religieuses non incluses.** L'Aïd el-Fitr, l'Aïd el-Adha, Awal Muharram, Achoura et le Mawlid dépendent du calendrier lunaire. Sur la période, environ 6 d'entre eux tombent un jour ouvré, tous pendant la conception (chemin critique) : les ajouter repousserait la fin du projet d'environ 6 jours ouvrés.
- **Taux horaires estimés**, et non issus de grilles salariales réelles.

## 📁 Contenu du dépôt

```
.
├── planning-projet-logiciel.mpp   # Le planning (Microsoft Project)
├── docs/
│   ├── gantt.png                  # Diagramme de Gantt généré
│   ├── surcharge-conception.png   # Charge de l'équipe de conception
│   └── plan.json                  # Données exportées du .mpp
└── scripts/
    ├── export_plan.ps1            # Export .mpp → plan.json (COM)
    └── charts.py                  # plan.json → graphiques (matplotlib)
```

## 🛠️ Reproduire les graphiques

```powershell
# 1. Ouvrir planning-projet-logiciel.mpp dans Microsoft Project, puis :
powershell -File scripts/export_plan.ps1

# 2. Générer les graphiques
pip install matplotlib
python scripts/charts.py docs/plan.json docs
```

## 🚀 Ouvrir le planning

- **Microsoft Project** 2016 ou plus récent : ouvrir `planning-projet-logiciel.mpp`.
- **Sans licence** : [ProjectLibre](https://www.projectlibre.com) (gratuit) lit les fichiers `.mpp`.

## ✅ Avancement

- [x] Calendrier algérien (dimanche → jeudi, jours fériés)
- [x] Structure de découpage (WBS) : 6 phases, 3 niveaux, 5 jalons
- [x] Durées et jalons
- [x] Dépendances (FD, DD, FF, DF) et chemin critique
- [x] Ressources et coûts, avec une surcharge volontaire
- [ ] Planification initiale (baseline)
- [ ] Résolution de la surcharge (présentation)

## 📜 Ancienne version

La première version de ce planning (380 jours, avec une revue du chemin critique faite en Python) est conservée dans la branche [`v1`](https://github.com/adelmerad/software-project-planning/tree/v1).
