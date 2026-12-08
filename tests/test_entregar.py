"""Cópia datada do painel (scripts/entregar.py): nome com a data, hora na segunda entrega do dia, conteúdo igual."""
import datetime as dt
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import entregar  # noqa: E402

AGORA = dt.datetime(2026, 12, 7, 21, 35, tzinfo=entregar.FUSO)


def test_nome_com_a_data_e_hora_so_na_segunda_entrega_do_dia():
    assert entregar.nome_entrega(AGORA, set()) == "mapa-rodovias-2026-12-07.html"
    assert entregar.nome_entrega(AGORA, {"mapa-rodovias-2026-12-06.html"}) == "mapa-rodovias-2026-12-07.html"
    assert entregar.nome_entrega(AGORA, {"mapa-rodovias-2026-12-07.html"}) == "mapa-rodovias-2026-12-07-21h35.html"


def test_data_de_brasilia_mesmo_com_relogio_em_utc():
    utc = dt.datetime(2026, 12, 8, 0, 35, tzinfo=dt.timezone.utc)  # 21h35 de 07/12 em Brasília
    assert entregar.nome_entrega(utc.astimezone(entregar.FUSO), set()) == "mapa-rodovias-2026-12-07.html"


def test_entregar_copia_o_painel_para_a_pasta(tmp_path):
    html = tmp_path / "mapa-rodovias.html"
    html.write_text("<!doctype html><title>painel</title>", encoding="utf-8")
    primeira = entregar.entregar(html, tmp_path / "entregas", AGORA)
    segunda = entregar.entregar(html, tmp_path / "entregas", AGORA)
    assert primeira.name == "mapa-rodovias-2026-12-07.html"
    assert segunda.name == "mapa-rodovias-2026-12-07-21h35.html"
    assert primeira.read_text(encoding="utf-8") == html.read_text(encoding="utf-8")


def test_entregar_sem_painel_avisa(tmp_path):
    with pytest.raises(FileNotFoundError, match="rode o build"):
        entregar.entregar(tmp_path / "mapa-rodovias.html", tmp_path / "entregas", AGORA)
