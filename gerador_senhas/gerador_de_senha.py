from colorama import Fore, Style ,init 
import random

# iniciare o colorama 
init(autoreset=true)

letras = list("abcdefghijklmnopqrstuvwxyz")
numeros = list("0123456789")
simbolos = list("!@#$%&*?")

def gerar_senha(tamanho, tipo):
    caracteres = []
    
    # tipo 1 somente letras 
    if tipo == 1 :
        caracteres = letras
        
    # tipo 2 letreas e numeros 
    elif tipo == 2 : 
        caracteres = letras + numeros 
        
    #tipo 3  letras , numeros e simbolos 
    elif tipo == 3 : 
        caracteres = letras + numeros + simbolos
        
    else:
        return None # caso digite algo errado 
    
    senha = ""
    
    # gerar senha 
    for _ in range(tamanho):
        senha += random.choice(caracteres)
        
    return senha 