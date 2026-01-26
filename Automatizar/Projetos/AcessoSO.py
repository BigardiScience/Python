import pyautogui
import time

#Acessando sistema ERP opção Ordem de compra para consultas
time.sleep(3)
print(pyautogui.position())


#Solicitação de Credenciais:
login = str(input("Digite seu login fabrik: "))
senha = input("Digite sua senha: ")
consulta = input(f'Qual o número da SO? ')
time.sleep(1)
#Acessando Fabrik
pyautogui.press('win')
pyautogui.write("Fabrik", interval= 0.05)
pyautogui.press("enter")
time.sleep(5)

#Entrando no Programa
time.sleep(3)
pyautogui.doubleClick(61,223)
time.sleep(2)
pyautogui.click(908,227)
pyautogui.write("P", interval=0.05)
time.sleep(3)
pyautogui.click(694,264)
pyautogui.write(login, interval=0.05)
pyautogui.press('tab')
time.sleep(1)
pyautogui.write(senha, interval=0.05)
pyautogui.press('enter')

#Dentro do programa
time.sleep(3)
pyautogui.doubleClick(895,338)  
time.sleep(3)
pyautogui.click(72,48)
time.sleep(1)
pyautogui.click(72,80)

#Consulta
time.sleep(1)
pyautogui.click(1104,213)
time.sleep(1)
pyautogui.write(consulta, interval=0.05)
time.sleep(1)
pyautogui.press('enter')






