import random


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
    print("=== TRI À BULLES (Bubble Sort) ===")
    print("1. Entrer une liste manuellement")
    print("2. Générer une liste aléatoire")
    choix = input("Choisissez une option (1, 2 ou 3) : ")

    if choix == "1":
        data = input("Entrez une liste de nombres séparés par des virgules : ")
        arr = [int(x) for x in data.split(",")]
    elif choix == "2":
        taille = int(input("Combien de nombres voulez-vous générer ? "))
        arr = [random.randint(0, 100) for _ in range(taille)]
        print(f"Liste générée : {arr}")
    else:
        print("Choix invalide.")
        return

    print("\nListe initiale :", arr)
    sorted_arr = bubble_sort(arr)
    print("\nListe triée :", sorted_arr)


if __name__ == "__main__":
    main()
