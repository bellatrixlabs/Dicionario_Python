import time
import requests
import pyttsx3
from bs4 import BeautifulSoup
from rich import print
from rich.console import Console
from rich.rule import Rule
from rich.panel import Panel
from rich.table import Table


engine = pyttsx3.init()


site_sinonimos = "https://www.sinonimos.com.br/"


site = "https://www.dicio.com.br/"
resultado = requests.get(site)

console = Console()

print("Conectando ao servidor...\n")
time.sleep(1)

if resultado.status_code == 200:
    console.print(
        Panel(
            f"[bold]Servidor:[/bold] {site}\n[bold]Status:[/bold] conectado.\n",
            style="green",
        )
    )

    console.print(">>> Tarefa concluída com sucesso.\n")
    time.sleep(1.5)
    print("\033c", end="")
else:
    console.print(
        Panel(
            f"[bold]Servidor:[/bold] {site}\n[bold]Status:[/bold] conectado.\n",
            style="red",
        )
    )
    time.sleep(1.5)
    print("\033c", end="")


console.print("[bold]📚 Dicionário Português[/bold]\n")

print("Consulte definições, sinônimos e significados de palavras.\n\n")


# console.rule("")

while True:
    resultado = requests.get(site)
    soup = BeautifulSoup(resultado.text, "html.parser")

    console.print("[bold]Área principal[/bold]\n")

    palavra_do_dia = soup.find("div", class_="home-feature-card__body")

    console.print(f"✒️ Palavra do dia: {palavra_do_dia.text}\n\n")

    console.rule(style="red")

    console.print(
        "Lista de opções\n\n[bold]1. Pesquisar palavra[/bold]\n[bold]2. Favoritos[/bold]\n[bold]3. Sinônimos[/bold]\n[bold]4. Sair\n[/bold]"
    )

    print("Selecione uma opção: \n")
    menu = input(">>> ")
    print("\n")

    if menu == "1":
        dicio = True
        while dicio:
            print("\033c", end="")

            print("Em fase de desenvolvimento... Pode conter erros.\n")

            checar_servidor = requests.get(site)
            if checar_servidor.status_code == 200:
                print("Dica: digite 'q' para voltar\n")

                palavra = input("Digite uma palavra: ")
                print("\n")

            if palavra == "q":
                print("\033c", end="")
                console.print("[red]>>> Voltando...[/red]\n")
                print("\n")
                time.sleep(1)
                print("\033c", end="")
                console.print("[bold]📚 Dicionário Português[/bold]\n")
                print("Consulte definições, sinônimos e significados de palavras.\n")
                break

            print("\n")

            print("\n")

            site1 = requests.get(site)
            resultado = requests.get(site + palavra + "/")

            console.print(
                f"Procurando a palavra '{palavra}' em [blue]{resultado.url}[/blue]\n"
            )
            time.sleep(1)

            soup = BeautifulSoup(resultado.text, "html.parser")

            if resultado.status_code == 200:
                console.print("[green]>>> Acesso concedido. [/green]\n")
                time.sleep(1)
                #   print("\033c", end="")

                significado = soup.find("h2", class_="tit-significado")

                for significados in soup.find_all("p", class_="significado"):
                    if significados:
                        print("\033c", end="")

                        console.print(f"{significado.text}:\n\n{significados.text}\n")

                        console.rule("", style="red")
                        print("Lista de opções\n")
                        console.print("1. Favoritar\n2. Ler em voz alta\n")
                        #   print("")

                        console.print(
                            "Dica: pressione [red]'ENTER'[/red] para prosseguir.\n"
                        )

                        escolha = input(">>> ")
                        print("\n")
                        time.sleep(1.5)

                        if escolha == "1":
                            doc = open("frases_favoritas.md", "a")
                            doc.write(
                                f"### {significado.text}\n\n{significados.text}\n\n"
                            )
                            doc.close()
                            console.print(
                                f">>> [green]'{significado.text}'[/green] favoritado com sucesso.\n"
                            )
                            time.sleep(1.8)

                        elif escolha == "2":
                            with console.status("🗣 Lendo... Aumente o volume.\n"):
                                engine.setProperty("voice", "pt")
                                engine.say(significado.text)
                                engine.runAndWait()
                                engine.say(significados.text)
                                engine.runAndWait()

                        else:
                            print("\033c", end="")
                            print("[bold]Prosseguindo...[/bold]\n")
                            time.sleep(1)

                            break

                    else:
                        console.print("[red]>>> Palavra não encontrada. [/red]\n")

            else:
                console.print(
                    f"[red]>>> Ocorreu um erro ao buscar a palavra '{palavra}'. Tente novamente! [/red]\n"
                )

    elif menu == "2":
        print("\033c", end="")
        print("Meus favoritos: \n")
        doc = open("frases_favoritas.md", "r")
        ler = doc.read()

        print(ler)

        while True:
            print("1. Voltar\n")

            escolha_2 = input(">>> ")
            print("\n")

            if escolha_2 == "1":
                print("\033c", end="")
                console.print("[red]>>> Voltando...[/red]\n")
                time.sleep(1)
                print("\033c", end="")

                console.print("[bold]📚 Dicionário Português[/bold]\n")
                print("Consulte definições, sinônimos e significados de palavras.\n")

                break

            else:
                console.print("[red]>>> Comando não definido.[/red]\n")

    elif menu == "3":
        print("\033c", end="")
        print("Em fase de desenvolvimento... Pode conter erros.\n")

        while True:
            print("Dica: digite 'q' para voltar. \n")

            sinonimo = input("Digite um sinônimo: ")
            print("\n")

            if sinonimo == "q":
                print("\033c", end="")
                console.print("[red]>>> Voltando...[/red]\n")
                time.sleep(1)
                print("\033c", end="")
                console.print("[bold]📚 Dicionário Português[/bold]\n")
                print("Consulte definições, sinônimos e significados de palavras.\n")

                break

            resultado = requests.get(site_sinonimos + sinonimo)
            soup = BeautifulSoup(resultado.text, "html.parser")

            console.print(
                f">>> Procurando sinônimo para '{sinonimo}' em [blue]{resultado.url}[/blue]\n"
            )
            time.sleep(1.8)

            console.print("[green]>>> Acesso concedido. [/green]\n")
            time.sleep(1)

            print("\033c", end="")

            #     print(f"URL: {resultado.url}\n")

            title_sino = soup.find("h1")
            print(title_sino.text)
            print("\n")

            for all_sino in soup.find_all("a", class_="sinonimo"):
                print(all_sino.text)
            print("\n")
            console.rule("", style="red")
            print("\n")

    elif menu == "4":
        console.print("[red]>>> Saindo...[/red]\n")
        time.sleep(1)
        print("\033c", end="")
        break

    else:
        console.print("[red]>>> Comando não definido.[/red]\n")
        time.sleep(1)
        print("\033c", end="")
        console.print("[bold]📚 Dicionário Português[/bold]\n")
        print("Consulte definições, sinônimos e significados de palavras.\n")
