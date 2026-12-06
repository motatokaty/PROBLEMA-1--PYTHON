DATOS_SESION= [
{"ID cliente": 4216990, "Duracion(seg)": 250, "Clics": 7},
{"ID cliente": 1089616, "Duracion(seg)": 120, "Clics": 5},
{"ID cliente": 1089378, "Duracion(seg)": 600, "Clics": 10},
{"ID cliente": 4019037, "Duracion(seg)": 60, "Clics": 2},
{"ID cliente": 100687, "Duracion(seg)": 900, "Clics": 15}]

def clasificacion_compromiso(D, C):
    if D > 180 and C > 8:
        return "Alto"
    elif D < 60 or C < 3:
        return "Bajo"
    else:
        return "Medio"
for cliente in DATOS_SESION:
    ID_cliente=cliente["ID cliente"]
    Duracion=cliente["Duracion(seg)"]
    Clics= cliente ["Clics"]
    Clasificacion= clasificacion_compromiso(Duracion,Clics)
    print(f"cliente{ID_cliente}:{Clasificacion}")
