# 21503027 NGUYEN DON Thomas

import random
from typing import List, Tuple, TypeVar

T = TypeVar("T")

# 1 Partie Guidée

CaseT = str
# les elements de CaseT sont soit " " soit "O" soit "X"

PlateauT = List[List[CaseT]]
# les elements de PlateauT sont des matrices 3x3

# Question 1

def plateau_vide() -> PlateauT:
    """Renvoie un plateau de jeu vide pour le tic-tac-toe."""

    return [[" "]*3 for _ in range(3)]

assert plateau_vide()[1][1] == " "
assert plateau_vide()[0][2] == " "

pla1 : PlateauT = plateau_vide()

# Question 2

def videt(pla: PlateauT, i: int, j: int) -> bool:
    """Précondition: (0 <= i <= 2) and (0 <= j <= 2)
    Renvoie True si la case de coordonnées (i,j) du plateau est vide,
    False sinon.
    """

    return pla[i][j] == " "

assert videt(pla1, 1, 1) == True
assert videt(pla1, 0, 2) == True

# Question 3

def jouex(pla: PlateauT, i: int, j: int) -> None:
    """***Procédure***
    Précondition: (0 <= i <= 2) and (0 <= j <= 2)
    Inscrit le symbole X dans la case de coordonnées (i,j) du plateau.
    """

    pla[i][j] = "X"

def joueo(pla: PlateauT, i: int, j: int) -> None:
    """***Procédure***
    Précondition: (0 <= i <= 2) and (0 <= j <= 2)
    Inscrit le symbole O dans la case de coordonnées (i,j) du plateau.
    """

    pla[i][j] = "O"

assert videt(pla1, 0, 2) == True
assert jouex(pla1, 1, 1) == None
assert joueo(pla1, 0, 2) == None
assert videt(pla1, 0, 2) == False

# Question 4

def dessine_plateaut(pla: PlateauT) -> str:
    """Renvoie une châine de caractère correspondant à un affichage du
    plateau: la case (0,0) étant en bas à gauche."""

    s_res : str = '/---\\\n'
    i : int
    j: int

    for j in range(3):
        s_res = s_res + "|"
        for i in range(3):
            s_res = s_res + pla[i][-j-1]
        s_res = s_res + "|\n"

    return s_res + '\\---/'

assert dessine_plateaut(pla1) == '/---\\\n|O  |\n| X |\n|   |\n\\---/'

# Question 5

def gagnet(pla: PlateauT, s: str) -> bool:
    """Précondition: (s == 'X') or (s == 'O')
    Renvoie True si le plateau est gagnant pour s, False sinon.
    """

    #lignes
    i1 : int
    j1 : int

    for i1 in range(3):
        if [pla[i1][j1] for j1 in range(3)] == [s]*3:
            return True

    #colonnes
    i2 : int
    j2 : int

    for j2 in range(3):
        if [pla[i2][j2] for i2 in range(3)] == [s]*3:
            return True

    #diagonale 1
    i3 : int

    if [pla[i3][i3] for i3 in range(3)] == [s]*3:
        return True

    #diagonale 2
    i4 : int

    if [pla[2-i4][i4] for i4 in range(3)] == [s]*3:
        return True

    return False

assert gagnet ([["O", " ", "X"], ["O", "X", " "], ["X", " ", " "]], "X") == True
assert gagnet ([["O", " ", "X"], ["O", "X", " "], ["X", " ", " "]], "O") == False
assert gagnet ([["X", " ", "O"], ["X", "O", " "], ["X", " ", " "]], "X") == True
assert gagnet ([["X", " ", "O"], ["O", "X", " "], ["X", " ", " "]], "X") == False
assert gagnet ([["O", "O", "O"], ["O", "O", "O"], ["O", "O", "O"]], "O") == True

# Question 6

def pleint(pla: PlateauT) -> bool:
    """Renvoie True si le plateau est plein, False sinon."""

    i: int
    j : int

    for i in range(3):
        for j in range(3):
            if videt(pla, i, j):
                return False
    return True

assert pleint ([["X", " ", "O"], ["O", "X", " "], ["X", " ", " "]]) == False
assert pleint ([["O", "X", "O"], ["X", "O", "X"], ["O", "X", "O"]]) == True

# Question 7

def cases_vides(pla: PlateauT) -> List[Tuple[int, int]]:
    """Renvoie les coordonnées des cases vides du plateau."""

    return [(i,j) for i in range(3) for j in range(3) if videt(pla, i, j)]

assert cases_vides(pla1) == [(0, 0), (0, 1),
                             (1, 0), (1, 2),
                             (2, 0), (2, 1), (2, 2)]


def tourt(pla: PlateauT, i: int, j: int) -> None:
    """***Procédure***
    Précondition: (0 <= i <= 2) and (0 <= j <= 2)
    Joue un tour entier de tic-tac-toe en supposant que le jouer joue
    en (i,j) et en faisant jouer l'ordinateur au hasard.
    Le joueur utilise le symbole X.
    """

    #joueur

    if videt(pla, i, j):
        jouex(pla, i, j)

        if gagnet(pla, 'X'):
            print(dessine_plateaut(pla) + "\n*** GAGNE ***")

        elif pleint(pla):
            print(dessine_plateaut(pla) + "\n*** EGALITE ***")

    #ordi

        else:
            i_ordi, j_ordi = random.choice(cases_vides(pla))
            joueo(pla, i_ordi, j_ordi)

            if gagnet(pla, 'O'):
                print(dessine_plateaut(pla) + "\n*** PERDU ***")
            elif pleint(pla):
                print(dessine_plateaut(pla) + "\n*** EGALITE ***")
            else:
                print(dessine_plateaut(pla))

    else:
        print(dessine_plateaut(pla) + "\n***CASE OCCUPEE !***")

plat_essai : PlateauT = plateau_vide()

# 3 Suggestion

Case2048 = str
# les elements de Case2048 sont soit " " soit une puissance de 2 allant de 2 à 2048 sous forme de chaîne de caractère.

Plateau2048 = List[List[Case2048]]
# les elements de Plateau2048 sont des matrices 4x4

def plateau2048_vide() -> Plateau2048:
    """Renvoie un plateau vide du jeu 2048."""

    return [[" "]*4 for _ in range(4)]

assert plateau2048_vide()[0][2] == " "
assert plateau2048_vide()[3][3] == " "

pla2 : Plateau2048 = plateau2048_vide()

def vide2048(pla: Plateau2048, i: int, j: int) -> bool:
    """Précondition: (0 <= i <= 3) and (0 <= j <= 3)
    Renvoie True si la case de coordonnées (i,j) du plateau est vide,
    False sinon.
    """

    return pla[i][j] == " "

assert vide2048(pla2, 0, 3) == True
assert vide2048(pla2, 1, 2) == True

def cases_vides2048(pla: Plateau2048) -> List[Tuple[int, int]]:
    """Renvoie les coordonnées des cases vides du plateau."""

    return [(i,j) for i in range(4) for j in range(4) if vide2048(pla, i, j)]

assert cases_vides2048(pla2) == [(0, 0), (0, 1), (0, 2), (0, 3),
                                 (1, 0), (1, 1), (1, 2), (1, 3),
                                 (2, 0), (2, 1), (2, 2), (2, 3),
                                 (3, 0), (3, 1), (3, 2), (3, 3)]

def plateau2048_depart() -> Plateau2048:
    """Renvoie aléatoirement un plateau de départ du jeu 2048."""

    pla_res : Plateau2048 = plateau2048_vide()

    for _ in range(2):
        i_ordi, j_ordi = random.choice(cases_vides2048(pla_res))
        pla_res[i_ordi][j_ordi] = random.choice(["2", "4"])

    return pla_res

def maximum2048(pla: Plateau2048) -> str:
    """Renvoie le nombre le plus grand dans le plateau, sous forme
    de chaîne de caractère, " " si le plateau est vide."""

    if pla == plateau2048_vide():
        return " "

    maxi : str = "2"

    for i in range(4):
        for j in range(4):
            # comparaison sur les entiers (en chaînes, "128" < "2")
            if pla[i][j] != " " and int(pla[i][j]) > int(maxi):
                maxi = pla[i][j]
    return maxi

assert maximum2048(pla2) == " "
assert maximum2048([["2", "128", " ", " "], [" "]*4, [" "]*4, [" "]*4]) == "128"

def plein2048(pla: Plateau2048) -> bool:
    """Renvoie True si le plateau est plein, False sinon."""

    i: int
    j : int

    for i in range(4):
        for j in range(4):
            if vide2048(pla, i, j):
                return False
    return True

def compacter(ligne: List[Case2048]) -> List[Case2048]:
    """Décale les nombres vers la gauche et fusionne si possible."""

    nombres : List[Case2048] = [nb for nb in ligne if nb != " "]
    l_res : List[str] = []

    i : int = 0
    while i < len(nombres):
        if i+1 < len(nombres) and nombres[i] == nombres[i+1]:
            fusion : str = str(int(nombres[i])*2)
            l_res.append(fusion)
            i = i + 2
        else:
            l_res.append(nombres[i])
            i = i + 1

    while len(l_res) < 4:
        l_res.append(" ")

    return l_res

assert compacter(["2", "2", " ", "4"]) == ["4", "4", " ", " "]
assert compacter(["2", "16", "32", "4"]) == ["2", "16", "32", "4"]

def miroir(l: List[T]) -> List[T]:
    """Renvoie la liste miroir à celle passée en argument."""

    l_res : List[T] = []
    i: int

    for i in range(len(l)):
        l_res.append(l[-i-1])
    return l_res

assert miroir([]) == []
assert miroir([1,2,3]) == [3,2,1]

def dessine_plateau2048(pla: Plateau2048) -> str:
    """Renvoie une châine de caractère correspondant à un affichage du
    plateau: la case (0,0) étant en haut à gauche."""

    s_res : str = '-'*29 + '\n'
    i : int
    j: int

    for i in range(4):
        s_res = s_res + "|" + (" "*6 + "|")*4 + "\n"

        for j in range(4):
            s_res = s_res + "| " + pla[i][j] + " "*(4-len(pla[i][j])) + " "

        s_res = s_res + "|\n|" + (" "*6 + "|")*4 + "\n"
        s_res = s_res + '-'*29 + "\n"

    return s_res

def coup_possible(pla: Plateau2048) -> bool:
    """Renvoie True s'il reste une case vide ou deux cases voisines
    (horizontalement ou verticalement) contenant le même nombre."""

    i : int
    j : int

    if not plein2048(pla):
        return True

    for i in range(4):
        for j in range(4):
            if j+1 < 4 and pla[i][j] == pla[i][j+1]:
                return True
            if i+1 < 4 and pla[i][j] == pla[i+1][j]:
                return True
    return False

assert coup_possible(pla2) == True
assert coup_possible([["2", "4", "2", "4"], ["4", "2", "4", "2"],
                      ["2", "4", "2", "4"], ["4", "2", "4", "2"]]) == False
assert coup_possible([["2", "2", "4", "8"], ["4", "8", "2", "4"],
                      ["8", "4", "8", "2"], ["2", "8", "4", "16"]]) == True

def tour2048(pla: Plateau2048, dir: str) -> None:
    """***Procédure***
    Précondition: dir in {"h", "b", "g", "d"}
    Réalise un tour du jeu 2048 selon la direction dir choisie par
    le joueur.
    """

    i : int
    j : int
    avant : Plateau2048 = [ligne[:] for ligne in pla]

    if dir == "g":
        for i in range(4):
            pla[i] = compacter(pla[i])

    elif dir == 'd':
        for i in range(4):
            pla[i] = miroir(compacter(miroir(pla[i])))

    elif dir == 'h':
        for j in range(4):
            colonne : List[Case2048] = [pla[i][j] for i in range(4)]
            colonne = compacter(colonne)
            for i in range(4):
                pla[i][j] = colonne[i]

    else:
        for j in range(4):
            colonne : List[Case2048] = [pla[i][j] for i in range(4)]
            colonne = miroir(compacter(miroir(colonne)))
            for i in range(4):
                pla[i][j] = colonne[i]

    # si le mouvement n'a rien changé, aucune case n'est ajoutée
    if pla == avant:
        print(dessine_plateau2048(pla) + '\n*** MOUVEMENT IMPOSSIBLE ***')
        return

    i_ordi, j_ordi = random.choice(cases_vides2048(pla))
    pla[i_ordi][j_ordi] = random.choice(["2", "4"])

    if maximum2048(pla) == '2048':
        print(dessine_plateau2048(pla) + '\n*** GAGNE ***')
    elif not coup_possible(pla):
        print(dessine_plateau2048(pla) + '\n*** PERDU ***')
    else:
        print(dessine_plateau2048(pla))


essai2048 : Plateau2048 = plateau2048_depart()
print(dessine_plateau2048(essai2048))
print("Rentrez tour2048(essai2048, dir) avec dir étant soit « h », « b », « g », ou « d ».")