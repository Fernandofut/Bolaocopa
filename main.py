def calcular_pontos_jogo(g1_real, g2_real, g1_palpite, g2_palpite):
    pontos = 0

    # Define o resultado (vencedor ou empate)
    resultado_real = "empate" if g1_real == g2_real else ("time1" if g1_real > g2_real else "time2")
    resultado_palpite = "empate" if g1_palpite == g2_palpite else ("time1" if g1_palpite > g2_palpite else "time2")

    # 1. Acertou o resultado (Vencedor ou Empate) -> +4 pontos
    if resultado_real == resultado_palpite:
        pontos += 4

    # 2. Acertou os gols exatos do Time 1 -> +2 pontos
    if g1_real == g1_palpite:
        pontos += 2

    # 3. Acertou os gols exatos do Time 2 -> +2 pontos
    if g2_real == g2_palpite:
        pontos += 2

    return pontos


def obter_gols(mensagem):
    while True:
        try:
            gols = int(input(mensagem))
            if gols >= 0:
                return gols
            print("Por favor, digite um número maior ou igual a zero.")
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.")


def rodar_bolao():
    print("=" * 50)
    print("         SISTEMA DE BOLÃO PERSONALIZADO         ")
    print("=" * 50)

    participante = input("Nome do Participante: ").strip()
    if not participante:
        participante = "Jogador"

    # 1. Escolha da Rodada
    while True:
        rodada = input("\nEscolha a Rodada (1, 2, 3 ou 4): ").strip()
        if rodada in ["1", "2", "3", "4"]:
            break
        print("Opção inválida! Escolha entre 1, 2, 3 ou 4.")

    # Estrutura para armazenar o resumo dos dados digitados
    resumo_rodada = []
    pontuacao_total = 0

    print(f"\n--- Iniciando a Rodada {rodada} para o jogador: {participante} ---")

    # Loop para cadastrar os grupos
    continuar_grupos = True
    num_grupo = 1

    while continuar_grupos:
        print(f"\n" + "#" * 15 + f" GRUPO {num_grupo} " + "#" * 15)

        # Loop para cadastrar os jogos dentro deste grupo
        continuar_jogos = True
        num_jogo = 1

        while continuar_jogos:
            print(f"\n-> Cadastrando Jogo {num_jogo} do Grupo {num_grupo}:")
            time1 = input("Nome da Seleção 1 (ex: Brasil 🇧🇷): ").strip()
            time2 = input("Nome da Seleção 2 (ex: Marrocos 🇲🇦): ").strip()

            if not time1 or not time2:
                print("Os nomes das seleções não podem ficar em branco. Digite novamente.")
                continue

            print(f"\n--- Placar que o {participante} colocou (Palpite) ---")
            palpite_g1 = obter_gols(f"Gols do {time1}: ")
            palpite_g2 = obter_gols(f"Gols do {time2}: ")

            print(f"\n--- Placar Real da partida (Vida Real) ---")
            real_g1 = obter_gols(f"Gols REAIS do {time1}: ")
            real_g2 = obter_gols(f"Gols REAIS do {time2}: ")

            # Calcula a pontuação do jogo atual
            pontos_jogo = calcular_pontos_jogo(real_g1, real_g2, palpite_g1, palpite_g2)
            pontuacao_total += pontos_jogo

            # Salva os dados do jogo na nossa lista de armazenamento
            resumo_rodada.append({
                "grupo": num_grupo,
                "jogo": f"{time1} vs {time2}",
                "palpite": f"{palpite_g1} x {palpite_g2}",
                "real": f"{real_g1} x {real_g2}",
                "pontos": pontos_jogo
            })

            print(f"\n> Pontos calculados para este jogo: {pontos_jogo} pts.")

            # Pergunta se quer continuar no mesmo grupo
            opcao_jogo = input("\nDeseja adicionar MAIS UM JOGO neste grupo? (S/N): ").strip().upper()
            if opcao_jogo != "S":
                continuar_jogos = False
            else:
                num_jogo += 1

        # Pergunta se quer criar outro grupo
        opcao_grupo = input(f"\nDeseja criar o GRUPO {num_grupo + 1}? (S/N): ").strip().upper()
        if opcao_grupo != "S":
            continuar_grupos = False
        else:
            num_grupo += 1

    # --- TELA FINAL: RETORNO DE TODOS OS DADOS E SOMA ---
    print("\n" + "=" * 50)
    print(f"       RESUMO FINAL DO BOLÃO - RODADA {rodada}       ")
    print("=" * 50)
    print(f"Participante: {participante}\n")

    # Mostra jogo por jogo o que foi armazenado
    for item in resumo_rodada:
        print(f"[Grupo {item['grupo']}] {item['jogo']}")
        print(f"  -> Seu Palpite: {item['palpite']}")
        print(f"  -> Placar Real: {item['real']}")
        print(f"  -> Pontos Ganhos: {item['pontos']} pts")
        print("-" * 40)

    print("=" * 50)
    print(f" PONTUAÇÃO TOTAL ACUMULADA: {pontuacao_total} PONTOS ")
    print("=" * 50)


if __name__ == "__main__":
    rodar_bolao()
