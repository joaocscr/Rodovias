"""Cópia datada do painel para entregar ao usuário: `entregas/mapa-rodovias-AAAA-MM-DD.html`.

Toda atualização, completa ou só de um domínio, termina com o painel enviado na conversa com a data no nome (passo 8
do roteiro "atualize" do CLAUDE.md). A data é a do dia da entrega no horário de Brasília. Se já houver uma entrega com
essa data, a nova leva também a hora (`mapa-rodovias-AAAA-MM-DD-HHhMM.html`), para as duas não se confundirem na
conversa. A pasta `entregas/` fica fora do git; o `mapa-rodovias.html` versionado continua com o nome de sempre.

Uso: python scripts/entregar.py   (imprime o caminho do arquivo a enviar)
"""
import datetime as dt
import shutil
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
FUSO = ZoneInfo("America/Sao_Paulo")


def nome_entrega(agora, existentes):
    """Nome do arquivo da entrega em `agora`; `existentes`: nomes já na pasta de entregas."""
    base = f"mapa-rodovias-{agora:%Y-%m-%d}"
    return f"{base}.html" if f"{base}.html" not in existentes else f"{base}-{agora:%Hh%M}.html"


def entregar(html, pasta, agora):
    """Copia `html` para `pasta` com o nome datado e devolve o caminho da cópia."""
    html, pasta = Path(html), Path(pasta)
    if not html.exists():
        raise FileNotFoundError(f"{html} não existe: rode o build antes de entregar")
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / nome_entrega(agora, {p.name for p in pasta.glob("*.html")})
    shutil.copy2(html, destino)
    return destino


if __name__ == "__main__":
    print(entregar(ROOT / "mapa-rodovias.html", ROOT / "entregas", dt.datetime.now(FUSO)).relative_to(ROOT))
