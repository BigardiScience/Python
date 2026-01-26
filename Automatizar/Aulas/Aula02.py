#Abrindo Excel e realizando uma conta de adição infinitamente

import pyautogui
import time

time.sleep(5)
print(pyautogui.position())

while True:
    time.sleep(1)
    pyautogui.click(326, 1149, duration=1)
    time.sleep(2)
    pyautogui.write("Excel", interval=1) ##escrevendo
    pyautogui.click(646,300, duration=1)
    time.sleep(3)

    #Iniciamos Excel
    pyautogui.click(646,300, duration=1)
    pyautogui.click(1546,50, duration=1)
    pyautogui.click(86,365, duration=1)

    #Iniciando Numeros para contagem
    pyautogui.write("2", interval=1)#Numero a digitado
    pyautogui.moveRel(0,40, duration=2)
    pyautogui.click()
    pyautogui.write("5", interval=1)#Numero b digitado
    pyautogui.moveRel(0,20, duration=2)
    pyautogui.click()
    pyautogui.write("=SOMA(a1+a2)")#Soma
    pyautogui.moveRel(0,50)
    pyautogui.click()#Gerar Soma
    #Fechar
    pyautogui.click(1819,27, duration=1)
    pyautogui.click(1649,34)
    pyautogui.click(1082,583)
    
    

