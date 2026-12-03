from automatos.automato_mercosul_convertido import validar
from automatos.identificador_placa import identificar_modelo

placa = "ABC-1234"

resultado = identificar_modelo(placa)

print(validar(placa))
print(f"O modelo da placa é: {resultado}")