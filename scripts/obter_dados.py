"""Baixa as versões dos dados usadas nos experimentos do notebook."""

import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from shutil import which
import ssl
from subprocess import run
from tempfile import NamedTemporaryFile
from urllib.error import URLError
from urllib.request import urlopen
from zipfile import BadZipFile, ZipFile


RAIZ = Path(__file__).resolve().parents[1]
REVISAO_ASSIN2 = "0ff9c86779e06855536d8775ce5550550e1e5a2d"
URL_ASSIN2 = f"https://huggingface.co/datasets/nilc-nlp/assin2/resolve/{REVISAO_ASSIN2}/data"
ASSIN2_SHA256 = {
    "train": "4e30f81122db3074eb23f00a8801c47cda1a2bc4e05eaea799439450e2762f44",
    "validation": "76da79e99919d4fed5888b3794e8a89fcb2635507ecd7d94965db11d45f86b33",
    "test": "7300d08098a74175b75c5be7c04ec06a69a09857f2cf5c6dbaeff59b6fbc2557",
}
URL_ONTOPT = "https://ontopt.dei.uc.pt/recursos/OntoPTv0.6_n3.zip"
ONTOPT_SHA256 = {
    "OntoPTv0.6.n3": "2358e11f08b91929fc55c61b45ba1f7e58e5b3240f360d376e022f94e7437bef",
    "LEIAME.txt": "09384562b1d74b4d9387ac926b691b0508d587268f8a84525feb8b51efe27219",
}


def baixar(url):
    """Lê o conteúdo pela rede com verificação dos certificados HTTPS."""
    try:
        with urlopen(url, timeout=60) as resposta:
            return resposta.read()
    except URLError as erro:
        # Em alguns sistemas, curl encontra certificados que o Python não carrega.
        curl = which("curl")
        if not isinstance(erro.reason, ssl.SSLCertVerificationError) or not curl:
            raise
        retorno = run(
            [curl, "--fail", "--silent", "--show-error", "--location", "--max-time", "60", url],
            capture_output=True,
            check=False,
        )
        if retorno.returncode:
            raise RuntimeError(retorno.stderr.decode(errors="replace").strip()) from erro
        return retorno.stdout


def verificar(conteudo, esperado, nome):
    """Confirma que o conteúdo é idêntico à revisão usada no projeto."""
    if sha256(conteudo).hexdigest() != esperado:
        raise ValueError(f"SHA-256 inesperado para {nome}.")


def existe(destino, esperado):
    if not destino.exists():
        return False
    caminho_relativo = destino.relative_to(RAIZ)
    if sha256(destino.read_bytes()).hexdigest() != esperado:
        raise ValueError(f"SHA-256 inesperado para {caminho_relativo}. Mova o arquivo para baixar a versão esperada.")
    print(f"Já disponível: {caminho_relativo}")
    return True


def salvar(destino, conteudo, esperado):
    verificar(conteudo, esperado, destino.name)
    destino.parent.mkdir(parents=True, exist_ok=True)
    # Uma gravação incompleta não deve aparecer como um arquivo pronto para o notebook.
    temporario = None
    try:
        with NamedTemporaryFile(dir=destino.parent, delete=False) as arquivo:
            temporario = Path(arquivo.name)
            arquivo.write(conteudo)
        temporario.replace(destino)
    finally:
        if temporario is not None:
            temporario.unlink(missing_ok=True)
    print(f"Disponível: {destino.relative_to(RAIZ)}")


def obter_assin2():
    pasta = RAIZ / "dados" / "originais" / "assin2"
    for divisao, esperado in ASSIN2_SHA256.items():
        destino = pasta / f"{divisao}.parquet"
        if not existe(destino, esperado):
            url = f"{URL_ASSIN2}/{divisao}-00000-of-00001.parquet"
            salvar(destino, baixar(url), esperado)


def obter_ontopt(arquivo_local):
    pasta = RAIZ / "OntoPT"
    faltantes = {
        nome: esperado
        for nome, esperado in ONTOPT_SHA256.items()
        if not existe(pasta / nome, esperado)
    }
    if faltantes:
        conteudo = arquivo_local.read_bytes() if arquivo_local else baixar(URL_ONTOPT)
        # Apenas os arquivos usados e os créditos são copiados do ZIP oficial.
        with ZipFile(BytesIO(conteudo)) as arquivo:
            for nome, esperado in faltantes.items():
                salvar(pasta / nome, arquivo.read(nome), esperado)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--arquivo-ontopt",
        type=Path,
        help="Usa uma cópia local do ZIP oficial do Onto.PT v0.6 N3.",
    )
    args = parser.parse_args()
    try:
        obter_assin2()
        obter_ontopt(args.arquivo_ontopt)
    except (OSError, ValueError, RuntimeError, KeyError, BadZipFile) as erro:
        parser.exit(status=1, message=f"Erro ao preparar os dados: {erro}\n")


if __name__ == "__main__":
    main()
