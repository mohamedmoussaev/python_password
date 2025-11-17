import hashlib
import re

def mot_de_passe_valide(mdps):
    # Vérifie la longueur
    if len(mdps) < 8:
        return False

    # Vérifie la présence d'une majuscule
    if not re.search(r"[A-Z]", mdps):
        return False

    # Vérifie la présence d'une minuscule
    if not re.search(r"[a-z]", mdps):
        return False

    # Vérifie la présence d'un chiffre
    if not re.search(r"[0-9]", mdps):
        return False

    # Vérifie la présence d'un caractère spécial
    if not re.search(r"[!@#$%^&*]", mdps):
        return False

    return True


# --- Programme principal ---
while True:
    mot_de_passe = input("Choisissez un mot de passe : ")

    if mot_de_passe_valide(mot_de_passe):
        print("✔ Mot de passe valide !")
        break
    else:
        print("❌ Mot de passe invalide. Veuillez réessayer.\n"
              "Exigences : 8 caractères, majuscule, minuscule, chiffre, caractère spécial (!@#$%^&*)\n")

# --- Hachage du mot de passe ---
hash_obj = hashlib.sha256(mot_de_passe.encode())
mot_de_passe_hache = hash_obj.hexdigest()

print("\nMot de passe crypté (SHA-256) :")
print(mot_de_passe_hache)

