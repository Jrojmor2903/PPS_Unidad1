
def esbinario(strbinario):
    if (strbinario) == "":
        return False
    for digito in strbinario:
        if digito != "1" and digito != "0":
            return False
    return True

        
        
