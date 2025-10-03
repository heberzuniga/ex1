import streamlit as st
from io import StringIO
import unittest
from decimal import Decimal
from domain import convert

st.set_page_config(page_title="Conversor con comisión", page_icon="💱", layout="centered")
st.title("💱 Conversor con comisión y redondeo bancario (HALF_EVEN)")

st.markdown(
    """
**Descripción rápida**  
Convierte un monto desde moneda origen a destino con un tipo de cambio (fx_rate), aplica comisión **1.4% + 0.30** y
redondea con **banca (half-to-even)** a 2 decimales usando `decimal.Decimal`.

**Reglas de negocio**  
- Rechazar resultados < **1.00** en moneda destino (`ValueError: Below minimum payout`).  
- Validar `amount > 0` y `fx_rate > 0`.  
    """
)

with st.form("convert_form"):
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Amount (moneda origen)", min_value=0.0, value=100.0, step=1.0)
    with col2:
        fx_rate = st.number_input("FX rate (destino/origen)", min_value=0.0001, value=6.96, step=0.01)
    submitted = st.form_submit_button("Convertir")

if submitted:
    try:
        out = convert(amount, fx_rate)
        st.success(f"Total en destino: {out} (Decimal)")
    except Exception as e:
        st.error(str(e))

st.divider()
st.subheader("🧪 Pruebas unitarias (unittest)")

if st.button("Run tests"):
    stream = StringIO()
    suite = unittest.defaultTestLoader.discover(".", pattern="test_*.py")
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    st.text(stream.getvalue())
    st.write(f"""
**Resumen**  
- Passed: {result.wasSuccessful()}  
- Ran: {result.testsRun}  
- Failures: {len(result.failures)}  
- Errors: {len(result.errors)}
""")
