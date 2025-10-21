def criptografar(mensagem, chave):
    mensagem = mensagem.lower()
    chave = chave.lower()
    resultado = ""
    i = 0
    for letra in mensagem:
        if letra.isalpha():
            letra_mensagem = ord(letra) - ord('a')
            letra_chave = ord(chave[i % len(chave)]) - ord('a')
            nova_letra = chr(((letra_mensagem + letra_chave) % 26) + ord('a'))
            resultado += nova_letra
            i += 1
        else:
            resultado += letra    
    return resultado    


def descriptografar(cifrado, chave):
    chave = chave.lower()
    resultado = ""
    i = 0
    for letra in cifrado:
        if letra.isalpha():    
            letra_mensagem = ord(letra) - ord('a')
            letra_chave = ord(chave[i % len(chave)]) - ord('a')
            nova_letra = chr(((letra_mensagem - letra_chave) % 26) + ord('a'))
            resultado += nova_letra
            i += 1
        else: 
            resultado += letra    
    return resultado    


mensagem = """Guarda Costeira informa à Marinha: Em 3.4567°S, 61.2345°W, navio com carga tóxica asiática foi apreendido. Risco ambiental elevado.

Acesso ao navio e tripulação restrito. Inspetores devem usar roupas especiais para inspeção.

Navio mantido a 50 km da costa. Comunicação via helicópteros. Área de 10 km ao redor isolada."""
chave = input("Digite a chave: ")

cifrado = criptografar(mensagem, chave)
decripto = descriptografar(cifrado, chave)
print(f"mensagem cifrada: {cifrado}")

print(f"mensagem descriptografada: {decripto}")
