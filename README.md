# Planificador de mantenimiento de flota

Programa mantenimientos por horas de motor y estima la fecha en que vencerán.

## Problema que resuelve
Un motor no vence por calendario sino por uso. Para cada embarcación se calculan las horas que faltan para el próximo mantenimiento, se marca `vencido`, `proximo` (10 % o menos del intervalo) u `ok`, y con las horas de uso diario se estima en cuántos días y en qué fecha tocará. La flota se ordena por urgencia.

## Cómo ejecutar
```bash
python3 main.py
python3 test_main.py
```

## Ejemplo
Un remolcador con 5.200 h, último mantenimiento a las 4.950 h e intervalo de 250 h ya está vencido; una lancha a la que le faltan 20 h usando 4 h/día vence en unos 5 días.

Proyecto educativo de Carlos Destrades (nonenine6534), serie de barcos y radares.
