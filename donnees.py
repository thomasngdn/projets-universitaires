import os
import random
from typing import Dict, List, Optional, Tuple, TypeVar
 
T = TypeVar("T")
 
try:
    import matplotlib.pyplot as plt
except ImportError:
    plt = None
 
Image = List[Tuple[float, float, float, float]]
# une image est une liste de segments (x1, y1, x2, y2)
 
def draw_line(x1: float, y1: float, x2: float, y2: float) -> Image:
    """Renvoie l'image formée du segment reliant (x1, y1) à (x2, y2)."""
 
    return [(x1, y1, x2, y2)]
 
def overlay(im1: Image, im2: Image) -> Image:
    """Renvoie l'image obtenue en superposant im1 et im2."""
 
    return im1 + im2
 
def show_image(im: Image) -> None:
    """Affiche l'image dans une fenêtre."""
 
    if plt is None:
        print("matplotlib n'est pas installé (pip install matplotlib) : "
              "impossible d'afficher la courbe.")
        return
 
    for (x1, y1, x2, y2) in im:
        plt.plot([x1, x2], [y1, y2], color="black")
    plt.xlim(-1.05, 1.05)
    plt.ylim(-1.05, 1.05)
    plt.show()
 
# ---------------------------------------------------------------------------
 
exemple1 : List[str] = ['"sport";"date";"participants";"vainqueur"\n',
                        '"boxe";2021-09-18;12;"Alice"\n',
                        '"boxe";2021-09-25;10;"Alice"\n',
                        '"karate";2021-09-26;19;"Carole"\n',
                        '"boxe";2021-10-02;8;"Bob"\n',
                        '"karate";2021-10-03;20;"Carole"\n',
                        '"tennis";2021-10-04;3;"Alice"\n',
                        '"boxe";2021-10-09;5;"Alice"\n',
                        '"karate";2021-10-10;20;"Damien"\n',
                        '"boxe";2021-10-16;6;"Carole"\n',
                        '"echecs";2021-09-17;120;"Bob"\n',
                        '"echecs";2021-09-24;120;"Bob"\n',
                        '"echecs";2021-10-01;120;"Carole"\n']
 
def ouvre_fichier(nom : str) -> List[str] :
    """ renvoie la liste des lignes du fichier texte ./nom.csv """
    with open("./"+nom+".csv", "r", encoding="utf-8") as f:
        return f.readlines()
 
# 1 Partie Guidée: Extraction d'information
# Question 1
 
def decompose_ligne(li: str, sep: str) -> List[str]:
    """Précondition: len(sep) == 1
    Renvoie une liste de chaînes de caractères, correspondant
    au découpage de li selon le caractère sep."""
 
    ligne : str = li
    l_res : List[str] = []
    mot : str = ""
    carac : str
 
    if ligne[-1:] == '\n':
        ligne = ligne[:-1]
 
    for carac in ligne:
        if carac == sep:
            l_res.append(mot)
            mot = ""
        else:
            mot = mot + carac
 
    if len(mot) != 0:
        l_res.append(mot)
 
    return l_res
 
assert decompose_ligne(exemple1[0], ";") == ['"sport"', '"date"', '"participants"', '"vainqueur"']
assert decompose_ligne(exemple1[3], ";") == ['"karate"', '2021-09-26', '19', '"Carole"']
assert decompose_ligne(exemple1[3], ",") == ['"karate";2021-09-26;19;"Carole"']
 
# Question 2
 
def enleve_guillemets(s: str) -> str:
    """Renvoie l'intérieur de la chaîne s si elle commence et finit par des doubles guillemets, renvoie la chaîne telle quelle sinon."""
 
    s_res : str = ""
    carac : str
 
    for carac in s:
        if carac != '"':
            s_res = s_res + carac
 
    return s_res
 
assert enleve_guillemets('"sport"') == 'sport'
assert enleve_guillemets('sport') == 'sport'
 
# Question 3
 
def enleve_guillemets_ligne(li: List[str]) -> List[str]:
    """Renvoie une liste correspondant à li dans laquelle on a
    enlevé les guillemets '"' qui entoure les éléments de li,
    quand c'est le cas."""
 
    return [enleve_guillemets(li[i]) for i in range(len(li))]
 
assert enleve_guillemets_ligne(['"sport"', '"date"', '" participants "', '" vainqueur "']) == ['sport', 'date', ' participants ', ' vainqueur ']
assert enleve_guillemets_ligne(['"karate"', '2021_09_26', '19', '"Carole"'])== ['karate', '2021_09_26', '19', 'Carole']
 
 
def lignes_propres(lis: List[str], sep: str) -> List[List[str]]:
    """Précondition: len(sep) == 1
    Renvoie une liste de liste de chaînes de caractères correspondant
    à la décomposition de chacune des lignes de lis dans laquelle on
    a enlevé les guillemets qui entourent chaque élément, quand
    c'est le cas."""
 
    lis_decompose : List[List[str]] = [decompose_ligne(lis[i], sep) for i in range(len(lis))]
    return [enleve_guillemets_ligne(lis_decompose[i]) for i in range(len(lis_decompose))]
 
assert lignes_propres(exemple1 , ";") == [['sport', 'date', 'participants', 'vainqueur'], ['boxe', '2021-09-18', '12', 'Alice'], ['boxe', '2021-09-25', '10', 'Alice'], ['karate', '2021-09-26', '19', 'Carole'], ['boxe', '2021-10-02', '8', 'Bob'], ['karate', '2021-10-03', '20', 'Carole'], ['tennis', '2021-10-04', '3', 'Alice'], ['boxe', '2021-10-09', '5', 'Alice'], ['karate', '2021-10-10', '20', 'Damien'], ['boxe', '2021-10-16', '6', 'Carole'], ['echecs', '2021-09-17', '120', 'Bob'], ['echecs', '2021-09-24', '120', 'Bob'], ['echecs', '2021-10-01', '120', 'Carole']]
 
 
# Question 5
 
def cherche_indice(e: T, li: List[T]) -> Optional[int]:
    """Renvoie le premier indice de li auquel apparaît e si c'est le cas, None sinon."""
 
    i: int
    for i in range(len(li)):
        if li[i] == e:
            return i
    return None
 
assert cherche_indice("sport", ['sport', 'date', 'participants', 'vainqueur']) == 0
assert cherche_indice("vainqueur", ['sport', 'date', 'participants', 'vainqueur']) == 3
assert cherche_indice("deces", ['sport', 'date', 'participants', 'vainqueur']) == None
 
# Question 6
 
lignes_ex1 : List[List[str]] = lignes_propres(exemple1 , ";")
 
def dictionnaire_compte(lis: List[List[str]], clef: str) -> Dict[str, int]:
    """Précondition: cherche_indice(clef, lis[0]) != None
    Renvoie un dictionnaire dont les clefs sont les données de la colonne
    clef du fichier et les valeurs sont leurs nombre d’occurences."""
 
    dico_res : Dict[str, int] = {}
    ligne : List[str]
 
    ind_clef : int = cherche_indice(clef, lis[0])
 
    for ligne in lis[1:]:
        if ligne[ind_clef] in dico_res.keys():
            dico_res[ligne[ind_clef]] = dico_res[ligne[ind_clef]] + 1
        else:
            dico_res[ligne[ind_clef]] = 1
 
    return dico_res
 
assert dictionnaire_compte(lignes_ex1 , "vainqueur") == {'Alice': 4, 'Carole': 4, 'Bob': 3, 'Damien': 1}
assert dictionnaire_compte(lignes_ex1 , "sport") == {'boxe': 5, 'karate': 3, 'tennis': 1, 'echecs': 3}
 
# Question 7
 
def dictionnaire_somme(lis: List[List[str]], clef: str, valeur: str) -> Dict[str, int]:
    """Précondition: (cherche_indice(clef, lis[0]) != None) and (cherche_indice(valeur, lis[0]) != None)
    Renvoie un dictionnaire dont les clefs sont les données de la colonne clef
    du fichier et la valeur associée à la clef k est la somme des données de
    la colonne valeur des lignes où k apparaît dans la colonne clef."""
 
    dico_res : Dict[str, int] = {}
    ligne : List[str]
 
    ind_clef : int = cherche_indice(clef, lis[0])
    ind_valeur : int = cherche_indice(valeur, lis[0])
 
    for ligne in lis[1:]:
        if ligne[ind_clef] in dico_res.keys():
            dico_res[ligne[ind_clef]] = dico_res[ligne[ind_clef]] + int(ligne[ind_valeur])
        else:
            dico_res[ligne[ind_clef]] = int(ligne[ind_valeur])
 
    return dico_res
 
assert dictionnaire_somme(lignes_ex1, "sport", "participants") == {'boxe': 41, 'karate': 59, 'tennis': 3, 'echecs': 360}
 
# 2 Suggestion
 
def est_bissextile(annee: int) -> bool:
    """Renvoie True si l'année est bissextile, False sinon."""
 
    return (annee % 4 == 0 and annee % 100 != 0) or (annee % 400 == 0)
 
assert est_bissextile(2020)
assert not est_bissextile(2021)
 
def jours_dans_mois(annee: int, mois: int) -> int:
    """Renvoie le nombre de jours dans le mois de l'année passée
    en argument."""
 
    if mois == 2:
        if est_bissextile(annee):
            return 29
        else:
            return 28
    if mois in {1, 3, 5, 7, 8, 10, 12}:
        return 31
    return 30
 
assert jours_dans_mois(2025, 9) == 30
assert jours_dans_mois(2024, 2) == 29
 
def date_en_jours(date: str) -> int:
    """Convertit une chaîne de caractère repreésentant
    une date sous la forme 'YYYY-MM-DD' en nombre de jours."""
 
    annee : int = int(decompose_ligne(date, '-')[0])
    mois : int = int(decompose_ligne(date, '-')[1])
    jour : int  = int(decompose_ligne(date, '-')[2])
 
    total : int = 0
    a: int
 
    for a in range(1, annee):
        if est_bissextile(a):
            total = total + 366
        else:
            total = total + 365
 
    m: int
 
    for m in range(1, mois):
        total = total + jours_dans_mois(annee, m)
 
    total = total + jour
 
    return total
 
assert date_en_jours('0001-01-01') == 1
assert date_en_jours('0001-12-31') == 365
 
def jours_depuis(date: str, date_init: str) -> int:
    """Convertit une date en durée (nombre de jours) depuis
    une date initiale."""
 
    return date_en_jours(date) - date_en_jours(date_init)
 
assert jours_depuis('0001-12-31', '0001-01-01') == 364
 
def dico_date_en_duree(dico: Dict[str, int]) -> Dict[int, int]:
    """Convertit un dictionnaire associant date et valeur en
    dictionnaire associant durée depuis la première date du
    dictionnaire et valeur.
    """
 
    return {jours_depuis(date, min(dico)):valeur for (date,valeur) in dico.items()}
 
Point = Tuple[float , float]
Courbe = List[Point]
 
def liste_assos_normal(dico: Dict[int, int]) -> Courbe:
    """Convertit un dictionnaire en une liste d'associations,
    triée et normalisée en [-1,1]."""
 
    l : List[Tuple[int, int]] = sorted(dico.items())
 
    xmax : int = max(dico)
    ymin : int = min(dico.values())
    ymax : int = max(dico.values())
 
 
    return [(2*x/xmax-1, 2*(y-ymin)/(ymax-ymin)-1) for (x,y) in l]
 
def segment(a: Point, b: Point) -> Image:
    """Renvoie l'image correspondant au segment reliant le point a et le point b."""
 
    x1, y1 = a
    x2, y2 = b
 
    return draw_line(x1, y1, x2, y2)
 
def image_courbe(c: Courbe) -> Image:
    """Renvoie l’image correspondant à la courbe c."""
 
    i : int
    image_finale : Image = segment(c[0], c[1])
 
    for i in range(1, len(c) - 1):
        point1 : Point = c[i]
        point2 : Point = c[i+1]
        seg : Image = segment(point1, point2)
        image_finale = overlay(image_finale, seg)
 
    return image_finale
 
# Etude tournois
 
affluence_date : Dict[str, int] = dictionnaire_somme(lignes_ex1, "date", "participants")
affluence_duree : Dict[int, int] = dico_date_en_duree(affluence_date)
courbe_affluence : Courbe = liste_assos_normal(affluence_duree)
 
# 3 Suggestion
 
def freq(dico: Dict[T, int]) -> Dict[T, float]:
    """Renvoie un dictionnaire de fréquences à partir de dico."""
 
    somme : int = sum(dico.values())
    return {cle:(valeur/somme) for (cle,valeur) in dico.items()}
 
# Le fichier covid19-20112021.csv doit être placé dans le dossier depuis
# lequel on lance le programme.
NOM_FICHIER_COVID : str = 'covid19-20112021'
 
if os.path.exists("./" + NOM_FICHIER_COVID + ".csv"):
 
    covid : List[str] = ouvre_fichier(NOM_FICHIER_COVID)
    lignes_covid : List[List[str]] = lignes_propres(covid, ";")
 
    deces_covid_date : Dict[str, int] = dictionnaire_somme(lignes_covid, "jour", "dc")
    deces_covid_duree : Dict[int, int] = dico_date_en_duree(deces_covid_date)
    courbe_deces_covid : Courbe = liste_assos_normal(deces_covid_duree)
    show_image(image_courbe(courbe_deces_covid))
 
    deces_covid_sexe : Dict[str, int] = dictionnaire_somme(lignes_covid, "sexe", "dc")
 
    assert abs(sum(freq(deces_covid_sexe).values()) - 1) < 1e-9
 
    freq_deces_covid_sexe : Dict[str, float] = freq(deces_covid_sexe)
    sexe: str
    proportion: float
 
    print("Proportions des décès cumulés de l'épidémie du Covid-19 en France depuis le début de l'épidémie jusqu'au 20 Novembre 2021:")
    for sexe, proportion in freq_deces_covid_sexe.items():
        print(round(proportion*100), "% des individus décédés étaient de sexe", sexe, ".")
 
else:
    print("Fichier", NOM_FICHIER_COVID + ".csv", "introuvable : la partie Covid-19 est ignorée.")
    print("Place-le dans le dossier d'où tu lances le programme.")
 