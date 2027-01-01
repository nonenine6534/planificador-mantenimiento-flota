from datetime import date
from main import estado, plan
hoy = date(2027, 1, 1)
vencido = {"nombre": "A", "horas_motor": 5200, "ultimo_mantenimiento_h": 4950, "intervalo_h": 250, "horas_dia": 8}
assert estado(vencido, hoy)["estado"] == "vencido"
assert estado(vencido, hoy)["faltan_h"] == 0
proximo = {"nombre": "B", "horas_motor": 1800, "ultimo_mantenimiento_h": 1570, "intervalo_h": 250, "horas_dia": 4}
assert estado(proximo, hoy)["estado"] == "proximo"
assert estado(proximo, hoy)["dias_estimados"] == 5
assert plan([proximo, vencido], hoy)[0]["nombre"] == "A"
print("5 pruebas OK")
