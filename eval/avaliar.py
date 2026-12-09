import csv
from pathlib import Path
from src.triagem import encaminhar


def main():
    with Path(__file__).with_name("dados.csv").open(encoding="utf-8") as arquivo:
        casos = list(csv.DictReader(arquivo))
    for nome, metodo in [("Artefato", encaminhar), ("Referência fixa", lambda texto: "iluminação")]:
        acertos = sum(metodo(c["texto"]) == c["rotulo"] for c in casos)
        print(f"{nome}: {acertos}/{len(casos)} ({acertos / len(casos):.1%})")


if __name__ == "__main__":
    main()
