import random


def lire_un_fichier(nom: str = nombre.txt):
    try:
        with open(nom, "r") as f:
            contenu = f.read.strip()
            arr = [int(x) for x in contenu.split(",")]
    except FileNotFoundError:
        print("Erreur : fichier introuvable.")
        return None


def bubble_sort(arr):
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
    print("Tri à bulles")
    print("1. Entrer une liste manuellement")
    print("2. Générer une liste aléatoire")
    print("3. Prendre une liste depuis un fichier")
    choix = input("Choisir une option (1, 2 ou 3) : ")

    if choix == "1":
        data = input("entrez une liste de nombres séparés par des virgules : ")
        arr = [int(x) for x in data.split(",")]
    elif choix == "2":
        taille = int(input("Combien de nombres voulez-vous générer ? "))
        arr = [random.randint(0, 100) for _ in range(taille)]
        print(f"Liste générée : {arr}")
    elif choix == "3":
        arr = lire_un_fichier()
        if arr is None:
            return
    else:
        print("Choix invalide.")
        return

    print("\nListe initiale :", arr)
    sorted_arr = bubble_sort(arr)
    print("\nListe triée :", sorted_arr)


if __name__ == "__main__":
    main()
()