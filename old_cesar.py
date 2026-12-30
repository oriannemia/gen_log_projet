#1.1 Le codage des caractères par des entiers

"""La fonction 'estMinuscule' retourne si un caractère donné en argument est une lettre minuscule ou non"""
def estMinuscule(car):
	return ord(car) <= 122 and ord(car) >= 97   # les minuscules sont comprises entre les bornes 97 et 122 en ASCII


"""La fonction 'estMajuscule' retourne si un caractère donné en argument est une lettre majuscule ou non"""
def estMajuscule(car):
	return ord(car) <= 90 and ord(car) >= 65    # les majuscules sont comprises entre les bornes 65 et 90 en ASCII


""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
#1.2 Le chiffrement de César

"""La fonction 'decalCar' retourne une nouvelle lettre décalée de n positions dans l'alphabet"""
def decalCar(car, n):		            # on travaille avec un caractère 'car' et un entier n (peut être négatif ou positif)
    result = ''                         # on initialise une chaîne 'result' à vide
    decal = chr(ord(car) + n)			# on calcule la lettre décalée 'decal'  

    if estMinuscule(car):				### si 'car' est une minuscule :		        
	    if not(estMinuscule(decal)):    ##  mais 'decal' est hors bornes :
			if ord(decal) > 122:            # si 'decal' est après les minuscules :
                diff = ord(decal) - 122     #   on calcule la différence avec 'z' (122)
                result = chr(96 + diff)     #   on continue le décalage à partir du début de l'alphabet
            else:                           # si 'decal' est avant les minuscules :
                diff = 97 - ord(decal)      #   on calcule la différence avec 'a' (97)
                result = chr(123 - diff)    #   on continue le décalage à partir de la fin de l'alphabet
        else:                           ##  sinon le résultat est bien le décalage calculé
            result = decal              

	elif estMajuscule(car):             ### même chose que précédemment mais avec les majuscules
        if not(estMajuscule(decal)):    
            if ord(decal) > 90:
                diff = ord(decal) - 90
                result = chr(64 + diff)
            else:
                diff = 65 - ord(decal)
                result = chr(91 - diff)
        else:
            result = decal 

    else:                               ### si 'car' n'est pas une lettre de l'alphabet, on n'applique pas de décalage
        result = car                    

    return result                       # on retourne 'result'


"""La fonction 'decalageStr' fonctionne comme la fonction 'decalageCar' mais transforme une chaîne de caractère au lieu d'un seul."""
def decalageStr(chaine, n):			# On travaille avec une chaine de caractère 'chaine' et un entier n
	decal = ''						# On initialise une chaine de caractère vide decal
	for e in chaine:				# Pour chaque caractère de 'chaine' :
		decal += decalageCar(e, n)	# On ajoute à decal l'équivalent décalé avec la fonction 'decalageCar'
	return decal					# On retourne decal
	

"""La fonction 'decodage' effectue l'inverse de la fonction 'decalageStr' et retourne une nouvelle chaîne (codée avec un décalage de n) décodée."""
def decodage(decal, n):					# On travaille avec une chaine de caractère 'decal'
	chaine = ''							# On initialise une chaine de caractère vide 'chaine'
	for e in decal:						# Pour chaque caractère de decal :
		chaine += decalageCar(e, -n)	# On ajoute à chaine l'équivalent décalé avec la fonction 'decalageCar'
	return chaine						# On retourne chaine
