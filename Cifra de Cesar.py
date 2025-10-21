def cifra_de_cesar(texto, chave, modo= 'encriptar'):
    resultado = ""

    if modo == 'decriptar':
        chave = -chave
        
    for caractere in texto:
        if 'A' <= caractere <= 'Z':
            novo_caractere_ord = (ord(caractere) - ord('A') + chave) % 26 + ord('A')
            resultado += chr(novo_caractere_ord)
        
        elif 'a' <= caractere <= 'z':
            novo_caractere_ord = (ord(caractere) - ord('a') + chave) % 26 + ord('a')
            resultado += chr(novo_caractere_ord)
            
        else: 
            resultado += caractere
            
    return resultado

chave = 3

mensagem_original = "Guarda Costeira informa à Marinha: Em 3.4567°S, 61.2345°W, navio com carga tóxica asiática foi apreendido.\nRisco ambiental elevado.\nAcesso ao navio e tripulação restrito. Inspetores devem usar roupas especiais para inspeção.\nNavio mantido a 50 km da costa. Comunicação via helicópteros. Área de 10 km ao redor isolada."

mensagem_encriptada = cifra_de_cesar(mensagem_original,chave, 'encriptar')
print(f"Mensagem Original: {mensagem_original}")
print(f"Chave: {chave}")
print(f"Mensagem encriptada: {mensagem_encriptada}")

print("-" * 20)

mensagem_decriptada = cifra_de_cesar(mensagem_encriptada, chave, 'decriptar')
print(f"mensagem Encriptada: {mensagem_encriptada}")
print(f"Chave: {chave}")
print(f"Mensagem Decriptada: {mensagem_decriptada}")




