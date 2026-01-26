import time
import pyautogui


solicitacao = str(input("Digite um programa: "))

#Acessando Fabrik
pyautogui.press('win')
pyautogui.write(solicitacao, interval= 1)
pyautogui.press("enter")
time.sleep(5)