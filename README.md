# Le défi : optimiser un skill sans rien perdre

`variants/depart/` contient le plugin `sc-depart`, avec un seul skill : `spec-checklist`. À partir d'une spec trop longue pour être validée d'une traite, il écrit une page de validation : des affirmations courtes, que l'humain accepte ou refuse une par une.

Le skill marche. Il est aussi lourd, lent et mal écrit. À vous de l'alléger sans perdre ce qu'il fait.

## Ce qu'il faut sur le poste

- Claude Code 2.1.269 ou plus (pour `claude plugin eval`), git 2.31 ou plus, Python 3.
- macOS, Linux (avec `bubblewrap` et `socat`) ou WSL2. Windows natif ne convient pas : `claude plugin eval` refuse d'accorder Bash sans bac à sable.

## Travailler

Remplacez partout `<nom>` par un nom à vous, que vous travailliez seul ou en groupe : en minuscules, sans espace ni accent.

```bash
cp -R variants/depart variants/<nom>
```

Dans `variants/<nom>/.claude-plugin/plugin.json`, changez `name` en `sc-<nom>`. Modifiez ensuite `variants/<nom>/skills/spec-checklist/`, puis mesurez :

```bash
bash tools/run_eval.sh <nom> sonnet 3
```

Comptez 4 à 8 minutes pour 3 runs. Le script affiche une ligne par run : score, coût, durée, contexte juste après le chargement du skill, nombre de sous-agents, lignes A et B.

Pour le déclenchement, 8 demandes (5 qui doivent déclencher le skill, 3 qui ne doivent pas) :

```bash
bash tools/run_declenchement.sh <nom> sonnet 3
```

## Rendre votre variante

Poussez seulement votre dossier, sur une branche à votre nom. Ne poussez jamais sur `main`.

```bash
git switch -c <nom>
git add variants/<nom>
git commit -m "Version de <nom>"
git push -u origin <nom>
```

Pour envoyer une nouvelle version, refaites `git add`, `git commit` et `git push`.

## Lire le détail d'un run

Dans `results/<variante>-<modèle>-<date>/` :

- `trace-N.tokens.txt` : tokens par modèle, contexte à chaque appel, caractères écrits et renvoyés par outil ;
- `trace-N.replay/cwd/out/page.html` : la page produite, à ouvrir dans un navigateur ;
- `report.html` : le rapport de `claude plugin eval`, avec les votes du juge.

## Règles

- Les cas de `evals/` et `evals-declenchement/` ne se modifient pas.
- Notez chaque levier : ce que vous changez, ce que vous en attendez, ce que la mesure montre.
- Un seul run ne prouve rien : comparez des séries de 3.
