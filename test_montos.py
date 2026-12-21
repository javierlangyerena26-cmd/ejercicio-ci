from montos import limpiar_monto


def test_quita_signo_y_comas():
    assert limpiar_monto("$1,250.50") == 1250.5


def test_none_regresa_none():
    assert limpiar_monto(None) is None