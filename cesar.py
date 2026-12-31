### Chiffrement de César
"""Ce module vise à simuler l'expérience d'un chiffrement de César.

FONCTIONS : 

    * estMinuscule()  : vérifie qu'un caractère est une lettre minuscule
    * estMajuscule()  : vérifie qu'un caractère est une lettre majuscule
    * decalCar()      : décale un caractère de 'n' pas dans l'alphabet
    * encode()        : encode une séquence de caractères
    * decode()        : décode une séquence de caractères
"""

# Manipulation des caractères
def estMinuscule(car):
    """La fonction 'estMinuscule' retourne si un caractère donné en argument est une lettre minuscule ou non

    ARGS : 

        * car : un caractère 

    RETURN : un booléen
    """
    return ord(car) <= 122 and ord(car) >= 97   # les minuscules sont comprises entre les bornes 97 et 122 en ASCII


def estMajuscule(car):
    """La fonction 'estMajuscule' retourne si un caractère donné en argument est une lettre majuscule ou non

    ARGS : 

        * car : un caractère 

    RETURN : un booléen
    """
    return ord(car) <= 90 and ord(car) >= 65    # les majuscules sont comprises entre les bornes 65 et 90 en ASCII


def decalCar(car, n=1):
    """La fonction 'decalCar' retourne une nouvelle lettre décalée de n positions dans l'alphabet

    ARGS : 

        * car : un caractère 
        * n   : un entier (PAR DÉFAUT : 1)

    RETURN : un caractère
    """
    # on travaille avec un caractère 'car' et un entier n (peut être négatif ou positif)
    result = ''                 # on initialise une chaîne 'result' à vide
    decal = chr(ord(car) + n)	# on calcule la lettre décalée 'decal'

    if estMinuscule(car):				### si 'car' est une minuscule :
        while not(estMinuscule(decal)):    ##  mais 'decal' est hors bornes :
            if ord(decal) > 122:            # si 'decal' est après les minuscules :
                diff = ord(decal) - 122     #   on calcule la différence avec 'z' (122)
                decal = chr(96 + diff)      #   on continue le décalage à partir du début de l'alphabet
            else:                           # si 'decal' est avant les minuscules :
                diff = 97 - ord(decal)      #   on calcule la différence avec 'a' (97)
                decal = chr(123 - diff)     #   on continue le décalage à partir de la fin de l'alphabet                 
        result = decal                     ##  sinon le résultat est bien le décalage calculé

    elif estMajuscule(car):             ### même chose que précédemment mais avec les majuscules
        while not(estMajuscule(decal)):
            if ord(decal) > 90:
                diff = ord(decal) - 90
                decal = chr(64 + diff)
            else:
                diff = 65 - ord(decal)
                decal = chr(91 - diff)
        result = decal

    else:                               ### si 'car' n'est pas une lettre de l'alphabet, on n'applique pas de décalage
        result = car

    return result                       # on retourne 'result'


# Manipulation des chaînes
def encode(chaine, n=1):			# on travaille avec une chaine de caractère 'chaine' et un entier n
    """La fonction 'encode' s'appuie sur la fonction 'decalCar' pour transformer une chaîne de caractères

    ARGS : 

        * chaine  : une chaîne de caractères
        * n       : un entier (PAR DÉFAUT : 1)

    RETURN : une chaîne de caractères
    """
    decal = ''						# on initialise une chaine vide 'decal'
    for car in chaine:				# pour chaque caractère de 'chaine' :
        decal += decalCar(car, n)	# on ajoute à 'decal' l'équivalent décalé avec la fonction 'decalCar'
    return decal					# on retourne 'decal'


def decode(chaine, n=1):			    # on travaille avec une chaine de caractère 'chaine' et un entier n
    """La fonction 'decode' effectue l'inverse de la fonction 'encode' et retourne une nouvelle chaîne décodée

    ARGS : 

        * chaine  : une chaîne de caractères
        * n       : un entier (PAR DÉFAUT : 1)

    RETURN : une chaîne de caractères
    """
    origin = ''							# on initialise une chaine vide 'origin'
    for car in chaine:					# pour chaque caractère de 'chaine' :
        origin += decalCar(car, -n)	    # on ajoute à 'origin' l'équivalent décalé avec la fonction 'decalCar'
    return origin						# on retourne 'origin'


### Corps du programme
if __name__ == "__main__":
    ### Tests
    print("*************** Batterie de test du chiffrement de César ***************\n")

    # Termes simples
    term = "blabla"
    coded_term = encode(term)
    print(f" Le terme '{term}' décalé de 1 donne :\n\t->  {coded_term}")
    print(f" Décodons '{coded_term}' :\n\t->  {decode(coded_term)}\n")

    coded_term = encode(term, 10)
    print(f" Le terme '{term}' décalé de 10 donne :\n\t->  {coded_term}")
    print(f" Décodons '{coded_term}' :\n\t-> {decode(coded_term, 10)}\n")

    # Plus complexes (avec des éléments hors alphabet et des majuscules)
    sent = "Oh! Un chat mange dans l'espace..."
    coded_sent = encode(sent)
    print(f" La phrase '{sent}' décalée de 1 donne :\n\t->  {coded_sent}")
    print(f" Décodons '{coded_sent}' :\n\t->  {decode(coded_sent)}\n")

    print("************************************************************************\n")
