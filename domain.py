from decimal import Decimal, ROUND_HALF_EVEN, getcontext

getcontext().prec = 28

FEE_RATE = Decimal("0.014")
FEE_FIXED = Decimal("0.30")
MIN_PAYOUT = Decimal("1.00")

def _dec(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))

def convert(amount: float, fx_rate: float) -> Decimal:
    """Convierte 'amount' desde moneda origen a destino con 'fx_rate'.
    Aplica comisión 1.4% + 0.30 en moneda destino y redondeo bancario (half-to-even) a 2 decimales.
    Lanza ValueError si el monto final es < 1.00 o si los parámetros no son válidos (>0).
    """
    amt = _dec(amount)
    rate = _dec(fx_rate)
    if amt <= 0 or rate <= 0:
        raise ValueError("amount and fx_rate must be > 0")
    gross = amt * rate
    fee = gross * FEE_RATE + FEE_FIXED
    total = gross - fee
    total = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)
    if total < MIN_PAYOUT:
        raise ValueError("Below minimum payout")
    return total
