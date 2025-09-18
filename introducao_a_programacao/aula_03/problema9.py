def progressoes(termo_inicial, razao, n):
    an_pa = termo_inicial + (n - 1) * razao
    an_pg = termo_inicial * (razao ** (n - 1))

    if an_pa > an_pg:
        return round(n * (termo_inicial + an_pa) / 2)
    else:
        if razao == 1:
            return round(termo_inicial * n)
        else:
            return round(termo_inicial * ((razao **n) - 1) / (razao - 1))