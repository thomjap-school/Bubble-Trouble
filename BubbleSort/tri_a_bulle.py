'''
Permet de trier comme dans un trie à bulle
'''


import random
import sys


def lire_un_fichier(nom: str = "nombre.txt"):
    '''
    permet de lire un fichier pour en tirer les nombres
    '''
    try:
        with open(nom, "r") as f:
            contenu = f.read()
            arr = [int(x) for x in contenu.split(",")]
            return arr
    except FileNotFoundError:
        print("Erreur : fichier introuvable.")
        return None


def bubble_sort(arr):
    '''
    fonction permettant de trier les nombres
    '''
    n = len(arr)
    for i in range(n):
        echange = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                echange = True
        print(f"Passage {i + 1} : {arr}")
        if not echange:
            break
    return arr


def main():
    '''
    fonction principale
    '''
    print("Tri à bulles")
    print("1. Entrer une liste manuellement")
    print("2. Générer une liste aléatoire")
    print("3. Prendre une liste depuis un fichier")
    try:
        choix = int(input("Choisir une option (1, 2 ou 3) : "))

        if choix == 1:
            data = input("entre une liste de nombres séparés avec virgules : ")
            arr = [int(x) for x in data.split(",")]
        elif choix == 2:
            taille = int(input("Combien de nombres voulez-vous générer ? "))
            arr = [random.randint(0, 100) for _ in range(taille)]
            print(f"Liste générée : {arr}")
        elif choix == 3:
            arr = lire_un_fichier()
            if arr is None:
                return
        else:
            print("Choix invalide.")
            return
        print("\nListe initiale :", arr)
        sorted_arr = bubble_sort(arr)
        print("\nListe triée :", sorted_arr)
    except ValueError:
        print("ce n'est pas un int")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterruption détectée. Arrêt du programme.")
        sys.exit()
