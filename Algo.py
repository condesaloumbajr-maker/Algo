phrase = "Bonjour tout le monde."

# Compteurs
longueur = 0
nb_mots = 1   # Il y a un mot de plus que le nombre d'espaces
voyelles = 0

liste_voyelles = "aeiouyAEIOUY"

for char in phrase:
    # Compte des caractères
    longueur += 1
    
    # Compte des mots
    if char == " ":
        nb_mots += 1
    
    # Compte des voyelles
    if char in liste_voyelles:
        voyelles += 1

print("Longueur de la phrase :", longueur)
print("Nombre de mots :", nb_mots)
print("Nombre de voyelles :", voyelles)
