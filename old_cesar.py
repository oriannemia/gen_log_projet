#1.1 Le codage des caractères par des entiers

"""La fonction 'estMinuscule' retourne si un caractère donné en argument est une lettre minuscule ou non"""
def estMinuscule(car):
	return ord(car) <= 122 and ord(car) >= 97   # les minuscules sont comprises entre les bornes 97 et 122 en ASCII


"""La fonction 'estMajuscule' retourne si un caractère donné en argument est une lettre majuscule ou non"""
def estMajuscule(car):
	return ord(car) <= 90 and ord(car) >= 65    # les majuscules sont comprises entre les bornes 65 et 90 en ASCII


""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
#1.2 Le chiffrement de César

"""La fonction 'decalageCar' retourne une nouvelle lettre minuscule décalée de n positions dans l'alphabet par rapport à une lettre, donnés en argument."""
def decalageCar(str, n):								# On travaille avec une lettre minuscule str et un entier n
	decal = chr(ord(str) + n)							# On calcule la lettre décalée decal
	if not(estMinuscule(decal)):						# Si decal n'est pas minuscule :
		if ord(decal) > 122 and ord(decal) < 123 + n :	# ------------
			diff = 123 - ord(str)						#  Résolution
			decal = chr(97 + n - diff)					#     des
		elif ord(decal) < 97 and ord(decal) > 97 + n:	#    divers
			diff = ord(str) - 96						#   détails,
			decal = chr(122 + n + diff)					#      et
		else:											#   erreurs.
			decal = str									# ------------
	return decal										# On retourne decal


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
