from enum import Enum

class ArticleType(Enum):
    BOOK = "book"
    CD = "cd"
    DVD = "dvd"
    MAGAZINE = "magazine"
    INVESTIGATION = "investigation"


def validar_nif_nie(documento):
    # Limpiar espacios, guiones y convertir a mayúsculas
    doc = documento.upper().replace("-", "").replace(" ", "")
    
    if len(doc) != 9:
        return False

    letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    
    # Mapeo para el NIE: X=0, Y=1, Z=2
    if doc[0] in "XYZ":
        prefijos = {"X": "0", "Y": "1", "Z": "2"}
        # Sustituimos la letra inicial por su valor numérico
        dni_temp = prefijos[doc[0]] + doc[1:]
    else:
        dni_temp = doc

    # Extraer los 8 números y la letra de control final
    numero_str = dni_temp[:8]
    letra_control = dni_temp[8]

    # Validar que los primeros 8 caracteres sean dígitos
    if not numero_str.isdigit():
        return False

    # Calcular la letra que corresponde al número (módulo 23)
    indice = int(numero_str) % 23
    if letras[indice] == letra_control:
        return True
    
    return False