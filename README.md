# Zero-shot classification — influence de l’orthographe

Expérimentation locale sous Fedora avec Python, Hugging Face Transformers et le modèle [facebook/bart-large-mnli](https://huggingface.co/facebook/bart-large-mnli).

## Protocole

Classer la phrase `This man likes Linux.` parmi trois catégories sans réentraîner le modèle. Les catégories `war` et `love` restent identiques ; seule l’orthographe de la troisième catégorie varie.

Le script original utilise le modèle par défaut du pipeline `zero-shot-classification`. Lors des essais, Transformers a sélectionné `facebook/bart-large-mnli` (révision affichée : `d7645e1`).

## Résultats observés

| Catégorie testée | Score de cette catégorie | love | war |
| --- | ---: | ---: | ---: |
| softwear | 54,06 % | 33,39 % | 12,55 % |
| softwar | 83,10 % | 12,28 % | 4,62 % |
| software | 98,66 % | 0,97 % | 0,37 % |

La catégorie testée arrive en tête dans les trois cas. Son score augmente de 44,60 points de pourcentage entre la première et la dernière variante.

Ces scores sont relatifs aux catégories proposées (classification exclusive par défaut), et non des mesures d’exactitude. Il s’agit d’un test exploratoire sur une seule phrase et un seul modèle ; aucune généralisation à d’autres modèles n’est établie.

## Reproduction

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python exercice_02.py
```

Modifier la catégorie `softwear` dans le script en `softwar`, puis en `software`, et relancer après chaque changement. Le modèle est téléchargé au premier lancement et exécuté localement.

Les versions des dépendances ont été relevées dans l’environnement local. Pour une reproduction plus stable, spécifier explicitement le modèle et sa révision dans le pipeline ; la sélection par défaut peut évoluer.
