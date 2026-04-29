# 104neutrinos

⚠️ **AVERTISSEMENT : Ce programme est un projet réalisé dans le cadre de la scolarité à Epitech. Conformément au règlement de l'école (politique anti-triche et norme), il est strictement interdit de réutiliser, copier ou s'inspirer de ce code pour vos propres projets. Tout plagiat est sanctionnable (généralement par la note de -42).**

## Description

Le projet **104neutrinos** est un outil mathématique écrit en Python permettant d'ajouter dynamiquement de nouvelles observations à des grandeurs statistiques existantes sans avoir besoin de conserver en mémoire toutes les valeurs précédentes.

Lorsqu'une nouvelle valeur est ajoutée, le programme actualise et affiche :
- Le nombre total de valeurs
- L'écart type (Standard deviation)
- La moyenne arithmétique (Arithmetic mean)
- La moyenne quadratique (Root mean square)
- La moyenne harmonique (Harmonic mean)

## Prérequis

- Python 3.x
- GNU Make

## Installation et Compilation

Pour créer l'exécutable à partir du code source, utilisez simplement le `Makefile` fourni :

```bash
make
```

Cela génèrera l'exécutable `104neutrinos` à la racine du projet.
Pour nettoyer les fichiers temporaires et l'exécutable, vous pouvez utiliser :
```bash
make clean
make fclean
```

## Utilisation

Le programme prend en compte 4 arguments initiaux qui représentent les statistiques de départ :

```bash
./104neutrinos n a h sd
```

- `n` : le nombre de valeurs initiales
- `a` : la moyenne arithmétique initiale
- `h` : la moyenne harmonique initiale
- `sd` : l'écart type initial

### Interactivité

Une fois lancé, le programme vous demandera d'entrer de nouvelles valeurs une par une :
```
Enter next value: 
```
Tapez simplement un nombre entier et appuyez sur Entrée. Le programme affichera les statistiques mises à jour selon votre entrée. 

Pour quitter proprement le programme, entrez :
```
END
```

*Note : Toute saisie invalide, argument textuel au démarrage, ou valeurs ne respectant pas les règles mathématiques (comme `h = 0` par exemple) entraîne le code de sortie `84` (norme d'erreur Epitech) et affiche un message d'aide.*
