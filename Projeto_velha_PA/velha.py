from random import randint

def criar_tabuleiro(tamanho=3):
  """Cria uma matriz tamanho x tamanho preenchida com 0 (vazio)."""
  return [[0 for _ in range(tamanho)] for _ in range(tamanho)]


def formatar_celula(valor):
  """Converte o valor se for 1 para 'X', se for 2 para 'O' e se for 0 para '.'"""
  if valor == 1:
    return "X"
  elif valor == 2:
    return "O"
  return "."


def exibir_tabuleiro(tabuleiro):
  """Exibe o tabuleiro formatado no console com índices."""
  tamanho = len(tabuleiro)
  print("    " + " ".join(str(c) for c in range(tamanho)))
  for i, linha in enumerate(tabuleiro):
    celulas = " ".join(formatar_celula(celula) for celula in linha)
    print(f" {i}  {celulas}")
  print()


def jogada_valida(tabuleiro, linha, coluna):
  """Verifica se a posição existe no tabuleiro e está vazia."""
  tamanho = len(tabuleiro)
  return (
      0 <= linha < tamanho
      and 0 <= coluna < tamanho
      and tabuleiro[linha][coluna] == 0
  )


def obter_jogada_usuario(tabuleiro, simbolo):
  """Solicita ao jogador humano uma jogada válida."""
  tamanho = len(tabuleiro)
  while True:
    try:
      linha = int(input(f"Jogador ({simbolo}) - linha (0 a {tamanho - 1}): "))
      coluna = int(input(f"Jogador ({simbolo}) - coluna (0 a {tamanho - 1}): "))
      if jogada_valida(tabuleiro, linha, coluna):
        return linha, coluna
      print("Jogada inválida! Escolha uma casa vazia dentro do tabuleiro.")
    except ValueError:
      print("Entrada inválida! Digite apenas números inteiros.")


def obter_jogada_computador(tabuleiro):
  """Escolhe aleatoriamente uma casa livre no tabuleiro."""
  tamanho = len(tabuleiro)
  while True:
    linha = randint(0, tamanho - 1)
    coluna = randint(0, tamanho - 1)
    if jogada_valida(tabuleiro, linha, coluna):
      return linha, coluna


def verificar_vitoria(tabuleiro, jogador):
  """Verifica se o jogador completou linha, coluna ou diagonal."""
  tamanho = len(tabuleiro)

  for linha in tabuleiro:
    if all(celula == jogador for celula in linha):
      return True

  for coluna in range(tamanho):
    if all(tabuleiro[linha][coluna] == jogador for linha in range(tamanho)):
      return True

  if all(tabuleiro[i][i] == jogador for i in range(tamanho)):
    return True

  if all(tabuleiro[i][tamanho - 1 - i] == jogador for i in range(tamanho)):
    return True

  return False


def verificar_empate(tabuleiro):
  """Retorna True se não houver mais casas vazias (0)."""
  return all(celula != 0 for linha in tabuleiro for celula in linha)


def escolher_modo():
  """Permite escolher entre 1 jogador (vs. Bot) ou 2 jogadores."""
  while True:
    print("\n--- MODO DE JOGO ---")
    print("1 - 1 Jogador (Você [X] vs. Computador [O])")
    print("2 - 2 Jogadores (Jogador 1 [X] vs. Jogador 2 [O])")
    opcao = input("Escolha uma opção (1 ou 2): ").strip()
    if opcao in ("1", "2"):
      return int(opcao)
    print("Opção inválida! Digite 1 ou 2.")


def jogar_velha(modo, tamanho=3):
  """Executa uma partida e retorna '1', '2' ou 'empate'."""
  tabuleiro = criar_tabuleiro(tamanho)
  jogador_atual = 1

  while True:
    exibir_tabuleiro(tabuleiro)
    simbolo = "X" if jogador_atual == 1 else "O"

    if jogador_atual == 1:
      linha, coluna = obter_jogada_usuario(tabuleiro, simbolo)
    else:
      if modo == 1:
        print("Turno do computador (O)...")
        linha, coluna = obter_jogada_computador(tabuleiro)
      else:
        linha, coluna = obter_jogada_usuario(tabuleiro, simbolo)

    tabuleiro[linha][coluna] = jogador_atual

    if verificar_vitoria(tabuleiro, jogador_atual):
      exibir_tabuleiro(tabuleiro)
      if modo == 1 and jogador_atual == 2:
        print("Computador (O) venceu!")
      else:
        print(f"Jogador {jogador_atual} ({simbolo}) venceu!")
      return jogador_atual

    if verificar_empate(tabuleiro):
      exibir_tabuleiro(tabuleiro)
      print("Empate!")
      return "empate"

    jogador_atual = 2 if jogador_atual == 1 else 1


def exibir_placar(placar, modo):
  """Exibe o placar acumulado da sessão."""
  nome_j2 = "Computador" if modo == 1 else "Jogador 2"
  print("\n--- PLACAR ---")
  print(f"Jogador 1 (X): {placar[1]}")
  print(f"{nome_j2} (O): {placar[2]}")
  print(f"Empates: {placar['empate']}")


if __name__ == "__main__":
  modo = escolher_modo()
  placar = {1: 0, 2: 0, "empate": 0}

  while True:
    resultado = jogar_velha(modo)
    if resultado == 1:
      placar[1] += 1
    elif resultado == 2:
      placar[2] += 1
    else:
      placar["empate"] += 1

    exibir_placar(placar, modo)
    continuar = input("\nDeseja jogar novamente? (s/n): ").strip().lower()
    if continuar != "s":
      print("Obrigado por jogar!")
      break