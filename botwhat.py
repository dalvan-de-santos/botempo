from pywhatkit import whats
from datetime import datetime
now = datetime.now()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
service = Service()
cidade = input("Digite a cidade: ")
id_grupo = "<ID_DO_GRUPO>"
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

url = f"https://tempo.clicrbs.com.br/ba/{cidade}"
driver.get(url)

try:
    temp = driver.find_element(By.CLASS_NAME, "temperature_now").text
    whats.sendwhatmsg_to_group(id_grupo, f"A temperatura em {cidade} é: {temp}ºc", now.hour, now.minute + 1)
except Exception as e:
    print(f"Erro ao obter a temperatura: {e}")