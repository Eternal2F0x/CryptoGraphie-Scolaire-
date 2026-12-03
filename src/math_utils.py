"""
Arithmétique modulaire : algorithme d'Euclide étendu et inverse modulaire.

JALON 1 — à compléter.
"""
from typing import Tuple
import math

# Algorithme d'Euclide étendu
# Retourne (g, u, v) tels que a*u + b*v = g = pgcd(a, b).
def extended_gcd(a: int, b: int) -> Tuple[int, int, int]:

    g = 0
    u = 1
    v = 0
    u_suiv = 0
    v_suiv = 1
    res = a
    reste = b
    nv_reste = 1

    # S'arrête quand le reste vaut 0, alors le res correspondra au PGCD
    while reste != 0: 
        """
        Étape	    res         reste	    quotient	nv_reste
        Tour 1:	    240	        46	        5	        10
        Tour 2:	    46	        10	        4	        6
        Tour 3:	    10	        6	        1	        4
        Tour 4:	    6	        4	        1	        2
        Tour 5:	    4	        2	        2	        0
        """

        # Calcul du quotient :
        quotient = res // reste             # 240//46 = 5

        # Calcul des valeurs :
        nv_reste = res - reste * quotient   # 240-(46*5) = 10
        nv_u = u - quotient * u_suiv        # 1-(5*0) = 1 pour 240*(1) 
        nv_v = v - quotient * v_suiv        # 0-(5*1) = -5 pour 46*(-5) 

        # L'ancien "suivant" devient l'actuel :
        res = reste         
        u = u_suiv
        v = v_suiv

        # Le "nouveau" devient le "suivant" :
        reste = nv_reste    
        u_suiv = nv_u
        v_suiv = nv_v

        assert a*u + b*v == res

    g = res
    if (g < 0):
        g = -g
        u = -u
        v = -v
    
    return(g, u, v)

# Inverse modulaire
# On cherche u tel que a*u = 1 (mod m)
def mod_inverse(a: int, m: int) -> int:
    # On récupère les valeurs du PGCD plus tôt
    (g,u,v) = extended_gcd(a,m)

    # a est inversible modulo m ssi pgcd(a, m) 
    if (g != 1):
        raise ValueError(f"{a} n'est pas inversible modulo {m} (PGCD = {g})")
    
    # On ramène u dans l'intervalle [1, m-1] grâce au modulo
    return u % m