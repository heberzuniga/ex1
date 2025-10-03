# ex1 — Conversor de moneda con comisiones y redondeo bancario (Streamlit + unittest)

**Problema real:** una pasarela aplica comisión **1.4% + 0.30** (en moneda destino), usa tipo de cambio mayorista y redondeo bancario (**half-to-even**) a 2 decimales. Si el pago neto es menor a **1.00**, se rechaza.

## Estructura
```
ex1/
├─ app.py             # UI Streamlit + botón para correr pruebas
├─ domain.py          # Lógica de negocio con Decimal (ROUND_HALF_EVEN)
├─ test_domain.py     # Pruebas unitarias con unittest
├─ requirements.txt   # Dependencias
└─ .gitignore
```

## Ejecutar localmente
```bash
python -m venv .venv
# Windows
. .venv/Scripts/activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Despliegue en Streamlit Community Cloud
1. Sube esta carpeta `ex1/` como **repo en GitHub** (o dentro de uno).  
2. Entra a [streamlit.io/cloud](https://streamlit.io/cloud), elige **New app**, conecta tu GitHub y selecciona:
   - **Repository**: tu repo
   - **Branch**: `main` (o la que uses)
   - **Main file path**: `ex1/app.py`
3. Deploy. Listo ✅

## Notas de implementación
- `domain.py` usa `decimal.Decimal` y `ROUND_HALF_EVEN` para evitar errores de punto flotante y cumplir con el redondeo bancario.
- Se lanzan `ValueError` cuando `amount <= 0`, `fx_rate <= 0` o el neto final es `< 1.00`.
- `test_domain.py` cubre casos típicos, borde de redondeo, error por mínimo y comparación de tasas.
