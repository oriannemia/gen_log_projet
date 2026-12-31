import pytest
from cesar import estMinuscule, estMajuscule, decalCar, encode, decode

def testMin():
    # Cas aléatoires (un vrai, un faux) :
    assert estMinuscule('j') == True
    assert estMinuscule('_') == False
    # Cas où c'est vrai (aux bornes 'a' et 'z') :
    assert estMinuscule('a') == True
    assert estMinuscule('z') == True
    # Cas où c'est faux (juste à l'extérieur des bornes) :
    assert estMinuscule('`') == False
    assert estMinuscule('{') == False

def testMaj():
    # Cas aléatoires (un vrai, un faux) :
    assert estMajuscule('J') == True
    assert estMajuscule('_') == False
    # Cas où c'est vrai (aux bornes 'A' et 'Z') :
    assert estMajuscule('A') == True
    assert estMajuscule('Z') == True
    # Cas où c'est faux (juste à l'extérieur des bornes) :
    assert estMajuscule('@') == False
    assert estMajuscule('[') == False

def testDecalCar():
    # Cas aléatoires (un vrai, un faux) :
    assert decalCar('a') == 'b'
    assert decalCar('b') != 'b'
    # Cas où n est plus grand que la taille de l'alphabet (n > 26) :
    assert decalCar('a', n=27) == 'b'
    assert decalCar('a', n=53) == 'b'
    # Cas où n est négatif
    assert decalCar('a', n=-1) == 'z'

def testEncode():
    # Cas aléatoires (un vrai, un faux) :
    assert encode("hello") == "ifmmp"
    assert encode("hello") != "ifmmK"
    # Cas où n est plus grand que la taille de l'alphabet (n > 26) :
    assert encode("hello", n=27) == "ifmmp"
    assert encode("hello", n=53) == "ifmmp"
    # Cas où n est négatif
    assert encode("hello", n=-1) == "gdkkn"

def testDecode():
    # Cas aléatoires (un vrai, un faux) :
    assert decode("ifmmp") == "hello"
    assert decode("ifmmK") != "hello"
    # Cas où n est plus grand que la taille de l'alphabet (n > 26) :
    assert decode("ifmmp", n=27) == "hello"
    assert decode("ifmmp", n=53) == "hello"
    # Cas où n est négatif
    assert decode("gdkkn", n=-1) == "hello"