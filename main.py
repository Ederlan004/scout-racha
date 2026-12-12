import json
import os
import flet as ft


def main(page: ft.Page):
    page.title = "Scout do Racha"
    page.theme_mode = ft.ThemeMode.DARK

    # 1. Pasta segura oficial do Android para salvar dados do app
    pasta_dados = os.getenv("FLET_APP_STORAGE_DATA", ".")
    ARQUIVO = os.path.join(pasta_dados, "dados_racha.json")

    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            jogadores = json.load(f)
    else:
        jogadores = {}

    # 2. Função que grava os dados no arquivo JSON
    def salvar_dados():
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(jogadores, f, indent=4, ensure_ascii=False)

    # 3. Elementos visuais do topo
    titulo = ft.Text(
        "⚽ Contabilizador do Racha",
        size=22,
        weight=ft.FontWeight.BOLD,
    )
    subtitulo = ft.Text(
        "Temporada 2027 (Segure o botão para -1)",
        size=13,
        color=ft.Colors.GREY_400,
    )
    campo_nome = ft.TextField(label="Nome do jogador", expand=True)
    lista_visual = ft.Column(spacing=10, scroll=ft.ScrollMode.AUTO, expand=True)

    # 4. Função para somar (+1) ou subtrair (-1)
    def alterar_ponto(nome, tipo, valor):
        if jogadores[nome][tipo] + valor >= 0:
            jogadores[nome][tipo] += valor
            salvar_dados()
            atualizar_tela()

    # 5. Função para excluir um jogador
    def excluir_jogador(nome):
        del jogadores[nome]
        salvar_dados()
        atualizar_tela()

    # 6. Função que redesenha a lista na tela
    def atualizar_tela():
        lista_visual.controls.clear()

        for nome, dados in jogadores.items():
            total = dados["gols"] + dados["assistencias"]

            texto = ft.Text(
                f"{nome}\nGols: {dados['gols']} | Assist: {dados['assistencias']} | Total: {total}",
                size=14,
                expand=True,
            )

            btn_gol = ft.Button(
                "+1 Gol",
                bgcolor=ft.Colors.GREEN_700,
                color=ft.Colors.WHITE,
                on_click=lambda e, n=nome: alterar_ponto(n, "gols", 1),
                on_long_press=lambda e, n=nome: alterar_ponto(n, "gols", -1),
            )

            btn_ass = ft.Button(
                "+1 Ass",
                bgcolor=ft.Colors.BLUE_700,
                color=ft.Colors.WHITE,
                on_click=lambda e, n=nome: alterar_ponto(n, "assistencias", 1),
                on_long_press=lambda e, n=nome: alterar_ponto(
                    n, "assistencias", -1
                ),
            )

            btn_excluir = ft.IconButton(
                icon=ft.Icons.DELETE,
                icon_color=ft.Colors.RED_400,
                on_click=lambda e, n=nome: excluir_jogador(n),
            )

            linha_jogador = ft.Row([texto, btn_gol, btn_ass, btn_excluir])
            lista_visual.controls.append(linha_jogador)

        page.update()

    # 7. Função para cadastrar novo jogador
    def adicionar_jogador(e):
        nome_digitado = campo_nome.value.strip()
        if nome_digitado and nome_digitado not in jogadores:
            jogadores[nome_digitado] = {"gols": 0, "assistencias": 0}
            campo_nome.value = ""
            salvar_dados()
            atualizar_tela()

    botao_add = ft.IconButton(
        icon=ft.Icons.PERSON_ADD, on_click=adicionar_jogador
    )
    linha_cadastro = ft.Row([campo_nome, botao_add])

    # 8. Monta a tela dentro de uma SafeArea
    conteudo = ft.Column(
        [titulo, subtitulo, linha_cadastro, ft.Divider(), lista_visual],
        expand=True,
    )
    page.add(ft.SafeArea(conteudo, expand=True))
    atualizar_tela()


ft.run(main)
