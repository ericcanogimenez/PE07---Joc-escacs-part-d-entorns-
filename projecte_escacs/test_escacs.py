import pytest
from main import tauler, peons, cavalls, es_peça_blanca, es_peça_negra

@pytest.fixture
def reset_tauler():
    global tauler
    tauler[:] = [["." for _ in range(8)] for _ in range(8)]
    yield

def test_peo_avançar_un(reset_tauler):
    tauler[6][0] = "P"

    import main
    main.pieza = "P"
    assert peons(6, 0, 5, 0, "B") == True

def test_peo_avançar_dos_inicial(reset_tauler):
    tauler[6][1] = "P"
    import main
    main.pieza = "P"
    assert peons(6, 1, 4, 1, "B") == True

def test_peo_no_avançar_dos_si_no_inicial(reset_tauler):
    tauler[5][1] = "P"
    import main
    main.pieza = "P"
    assert peons(5, 1, 3, 1, "B") == False

def test_peo_captura_diagonal(reset_tauler):
    tauler[6][2] = "P"
    tauler[5][3] = "p"
    import main
    main.pieza = "P"
    assert peons(6, 2, 5, 3, "B") == True

def test_peo_no_captura_recte(reset_tauler):
    tauler[6][4] = "P"
    tauler[5][4] = "p"
    import main
    main.pieza = "P"
    assert peons(6, 4, 5, 4, "B") == False

def test_peo_negre_avançar(reset_tauler):
    tauler[1][0] = "p"
    import main
    main.pieza = "p"
    assert peons(1, 0, 2, 0, "N") == True

def test_cavall_moviment_L(reset_tauler):
    tauler[4][4] = "C"
    assert cavalls(4, 4, 6, 5) == True
    assert cavalls(4, 4, 2, 3) == True

def test_cavall_salta_peçes(reset_tauler):
    tauler[7][1] = "C"
    tauler[6][1] = "P" 
    assert cavalls(7, 1, 5, 2) == True

def test_cavall_captura(reset_tauler):
    tauler[4][4] = "C"
    tauler[6][5] = "p"
    assert cavalls(4, 4, 6, 5) == True

def test_cavall_no_menja_aliat(reset_tauler):
    tauler[4][4] = "C"
    tauler[6][5] = "P"
    assert cavalls(4, 4, 6, 5) == False

def test_cavall_moviment_invalid(reset_tauler):
    tauler[4][4] = "C"
    assert cavalls(4, 4, 4, 5) == False 

def test_cavall_fora_rang(reset_tauler):
    tauler[0][0] = "C"
    assert cavalls(0, 0, 2, 1) == True
