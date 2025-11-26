#!/usr/bin/env python3
import os
from modules.detection import detect_hash, suggest_mode
from modules.hash_runner import run_hashcat_auto, run_hashcat_wordlist
from modules.logger import show_logs, log_result

def clear():
    os.system("clear")

def menu_detection(hash_value):
    print("\n=== DÉTECTION DU HASH ===")
    result = detect_hash(hash_value)
    print(f"Type détecté : {result}")
    log_result(f"Détection : {hash_value} → {result}")

def menu_hashcat(hash_value):
    print("\n=== CHOIX DU MODE HASHCAT ===")
    print("1. Attaque par dictionnaire (wordlist)")
    print("2. Auto (best mode selon le hash détecté)")

    choix = input("Votre choix : ").strip()

    if choix == "1":
        path = input("\nVeuillez saisir le chemin complet du dictionnaire : ")
        mode = suggest_mode(hash_value)
        print(f"Mode proposé : {mode}")
        run_hashcat_wordlist(hash_value, mode, path)

    elif choix == "2":
        run_hashcat_auto(hash_value)

    else:
        print("Choix invalide.")

def main_menu():
    while True:
        print("\n========== HASH ASSISTANT ==========")
        print("1. Détection du type de hash")
        print("2. Lancement Hashcat (dictionnaire ou auto)")
        print("3. Voir les logs")
        print("4. Quitter")
        print("==================================")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            h = input("Entrez le hash : ")
            menu_detection(h)

        elif choix == "2":
            h = input("Entrez le hash : ")
            menu_hashcat(h)

        elif choix == "3":
            print("\n=== LOGS ===\n")
            print(show_logs())

        elif choix == "4":
            print("Au revoir !")
            exit(0)

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main_menu()
