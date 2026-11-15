import time
import requests
from bs4 import BeautifulSoup
from rich.console import Console
from rich.panel import Panel
from rich import print
from rich.rule import Rule

site = "https://www.dicio.com.br/"

console = Console()

console.rule("📚 [bold]Dicionário\n")
print("\n")

dicio = True
while dicio:
    palavra = input("Digite uma palavra: ")
    print("\n")

    print(f"Procurando a palavra '{palavra}' em [blue]{site + palavra}")

    print("\n")

    with console.status("Aguarde..."):
        site1 = requests.get(site)
        resultado = requests.get(site + palavra + "/")
        soup = BeautifulSoup(resultado.text, "html.parser")

        if resultado.status_code == 200:
            console.print("[green] >>> Acesso concedido. \n")
            time.sleep(1)

            significado = soup.find("h2", class_="tit-significado")

            for significados in soup.find_all("p", class_="significado"):
                if significados:
                    console.print(
                        Panel(f"{significados.text}\n", title=significado.text)
                    )

                else:
                    console.print("[red]Palavra não encontrada. \n")

        else:
            console.print(
                f"[red] >>> Ocorreu um erro ao buscar a palavra '{palavra}'. Tente novamente! \n"
            )

        time.sleep(1)
