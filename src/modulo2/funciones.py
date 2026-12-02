def estaEnRango(valor, minimo, maximo):
    if not valor.isdigit():
        return False
    else:
        valor= int(valor)
        if valor < maximo and valor > minimo: return True
        
def estaEnLista(valor, lista):
    valor= int(valor)
    for digito in lista:
        if valor == digito : return True
    return False
