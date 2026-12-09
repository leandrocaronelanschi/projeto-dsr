"""Encaminhamento inicial de manifestações por assunto."""
import re
import unicodedata

TERMOS = {
    "iluminação": {"lampada", "poste", "luminaria"},
    "limpeza": {"lixo", "entulho", "coleta"},
    "vias": {"buraco", "asfalto", "pavimento"},
}


def encaminhar(texto):
    # E-01: uniformizar acentos e caixa, preservando limites de palavras.
    forma = unicodedata.normalize("NFD", texto.casefold())
    palavras = set(re.findall(r"[a-z]+", "".join(c for c in forma if not unicodedata.combining(c))))
    # E-02: identificar os serviços mencionados.
    assuntos = [nome for nome, termos in TERMOS.items() if palavras & termos]
    # E-03 e E-04: encaminhar ambiguidades e casos desconhecidos para revisão.
    return assuntos[0] if len(assuntos) == 1 else "revisão"
