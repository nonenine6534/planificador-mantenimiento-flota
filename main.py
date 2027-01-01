"""Planificador de mantenimiento de flota por horas de motor.

El mantenimiento vence por uso, no solo por calendario: se estima en
cuántos días vencerá según las horas diarias de cada embarcación.
"""
from datetime import date, timedelta


def estado(b, hoy=None):
    hoy = hoy or date.today()
    faltan_h = b["intervalo_h"] - (b["horas_motor"] - b["ultimo_mantenimiento_h"])
    uso = b.get("horas_dia", 0)
    dias = round(faltan_h / uso) if uso > 0 else None
    if faltan_h <= 0:
        clase = "vencido"
    elif faltan_h <= b["intervalo_h"] * 0.1:
        clase = "proximo"
    else:
        clase = "ok"
    fecha = hoy + timedelta(days=dias) if dias is not None and dias >= 0 else None
    return {**b, "faltan_h": faltan_h, "dias_estimados": dias,
            "fecha_estimada": fecha.isoformat() if fecha else None, "estado": clase}


def plan(flota, hoy=None):
    orden = {"vencido": 0, "proximo": 1, "ok": 2}
    return sorted((estado(b, hoy) for b in flota),
                  key=lambda b: (orden[b["estado"]], b["faltan_h"]))


if __name__ == "__main__":
    flota = [
        {"nombre": "Remolcador 1", "horas_motor": 5200, "ultimo_mantenimiento_h": 4950, "intervalo_h": 250, "horas_dia": 8},
        {"nombre": "Lancha 2", "horas_motor": 1800, "ultimo_mantenimiento_h": 1600, "intervalo_h": 250, "horas_dia": 4},
        {"nombre": "Patrullera 3", "horas_motor": 900, "ultimo_mantenimiento_h": 850, "intervalo_h": 250, "horas_dia": 6},
    ]
    for b in plan(flota, date(2027, 1, 1)):
        print(b["nombre"], b["estado"], "faltan", b["faltan_h"], "h,", b["dias_estimados"], "días ->", b["fecha_estimada"])
