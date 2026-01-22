# Programme pour convertir un texte en binaire

# Demander à l'utilisateur de taper un texte
texte = input("Tape ton texte :")

# Conversion de chaque caractère en binaire
binaire = ' '.join(format(ord(lettre), '08b') for lettre in texte)

# Afficher le résultat
print("Ton texte en binaire :")
print(binaire)
