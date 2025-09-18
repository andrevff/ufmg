def tamanho_maior_string(lista_strings):

    if not lista_strings:
        return 0
    tamanho_max = 0
    for s in lista_strings:
        if len(s) > tamanho_max:
            tamanho_max = len(s)
            
    return tamanho_max