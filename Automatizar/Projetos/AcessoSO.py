"""
Robô de consulta de Ordem de Compra (SO) no ERP Fabrik.

O que ele faz, sozinho:
  1. abre o Fabrik pelo menu Iniciar;
  2. entra no módulo certo e faz login;
  3. abre a tela de Ordens de Compra;
  4. pesquisa o número da SO informado.

Como usar:
  python AcessoSO.py            -> roda a consulta
  python AcessoSO.py calibrar   -> mostra a posição do mouse para ajustar os cliques

Segurança: leve o mouse para o canto superior esquerdo da tela a qualquer
momento para interromper o robô (FAILSAFE do pyautogui).
"""
import sys
import time
from getpass import getpass

import pyautogui

pyautogui.FAILSAFE = True   # mouse no canto superior esquerdo = parada de emergência
pyautogui.PAUSE = 0.3       # pequena pausa entre cada ação

# Posições dos cliques na tela (x, y). Mudou a resolução ou o layout?
# Rode "python AcessoSO.py calibrar" e atualize os valores aqui.
POSICOES = {
    "icone_programa": (61, 223),
    "campo_modulo": (908, 227),
    "campo_login": (694, 264),
    "menu_compras": (895, 338),
    "menu_consultas": (72, 48),
    "ordem_de_compra": (72, 80),
    "campo_pesquisa": (1104, 213),
}

ESPERA_ABRIR = 5   # segundos para o Fabrik abrir
ESPERA_TELA = 3    # segundos para cada tela carregar


def calibrar():
    """Mostra a posição do mouse a cada segundo, para mapear os cliques."""
    print("Passe o mouse sobre cada botão e anote a posição. Ctrl+C para sair.")
    try:
        while True:
            x, y = pyautogui.position()
            print(f"x={x:4d}  y={y:4d}", end="\r")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nCalibração encerrada.")


def digitar(texto):
    pyautogui.write(texto, interval=0.05)


def abrir_fabrik():
    pyautogui.press("win")
    digitar("Fabrik")
    pyautogui.press("enter")
    time.sleep(ESPERA_ABRIR)


def fazer_login(login, senha):
    pyautogui.doubleClick(*POSICOES["icone_programa"])
    time.sleep(2)
    pyautogui.click(*POSICOES["campo_modulo"])
    digitar("P")
    time.sleep(ESPERA_TELA)
    pyautogui.click(*POSICOES["campo_login"])
    digitar(login)
    pyautogui.press("tab")
    digitar(senha)
    pyautogui.press("enter")
    time.sleep(ESPERA_TELA)


def abrir_ordens_de_compra():
    pyautogui.doubleClick(*POSICOES["menu_compras"])
    time.sleep(ESPERA_TELA)
    pyautogui.click(*POSICOES["menu_consultas"])
    time.sleep(1)
    pyautogui.click(*POSICOES["ordem_de_compra"])
    time.sleep(1)


def consultar_so(numero):
    pyautogui.click(*POSICOES["campo_pesquisa"])
    digitar(numero)
    pyautogui.press("enter")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "calibrar":
        calibrar()
        return

    login = input("Login do Fabrik: ").strip()
    senha = getpass("Senha (não aparece na tela): ")
    numero_so = input("Número da SO: ").strip()

    if not numero_so.isdigit():
        print("O número da SO deve conter apenas dígitos.")
        return

    print("O robô começa em 3 segundos. Não mexa no mouse e no teclado.")
    time.sleep(3)

    inicio = time.time()
    try:
        abrir_fabrik()
        fazer_login(login, senha)
        abrir_ordens_de_compra()
        consultar_so(numero_so)
    except pyautogui.FailSafeException:
        print("Robô interrompido pelo usuário.")
        return

    print(f"Consulta da SO {numero_so} concluída em {time.time() - inicio:.0f} segundos.")


if __name__ == "__main__":
    main()
