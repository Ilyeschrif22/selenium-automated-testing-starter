from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

import time

driver = webdriver.Chrome()

driver.get("http://localhost:5173")   

username = driver.find_element(By.ID, "username")
username.send_keys("admin")

password = driver.find_element(By.ID, "password")
password.send_keys("admin")

login_button = driver.find_element(By.ID, "kc-login")
login_button.click()

time.sleep(8)

request_button = driver.find_element(By.ID, "requests")
request_button.click()

time.sleep(1)

add_demande_button = driver.find_element(By.ID, "add-demande-button")
add_demande_button.click()

typeDemande_dropdown = Select(driver.find_element(By.ID, "typeDemande"))
typeDemande_dropdown.select_by_index(1)

nomFamille = driver.find_element(By.ID, "nomFamille")
nomFamille.send_keys("Doe")

prenom = driver.find_element(By.ID, "prenom")
prenom.send_keys("John")

dateNaissance = driver.find_element(By.ID, "dateNaissance")
dateNaissance.send_keys("01/01/1990")

genre = Select(driver.find_element(By.ID, "genre"))
genre.select_by_index(1)

situationFamiliale = Select(driver.find_element(By.ID, "situationFamiliale"))
situationFamiliale.select_by_index(1)

cin = driver.find_element(By.ID, "cin")
cin.send_keys("10010055")

cin_validate_button = driver.find_element(By.ID, "cin-validate-button")
cin_validate_button.click()

secteurActivite = Select(driver.find_element(By.ID, "secteurActivite"))
secteurActivite.select_by_index(1) 

activite = Select(driver.find_element(By.ID, "activite"))
activite.select_by_index(1)

telephone = driver.find_element(By.ID, "telephone")
telephone.send_keys("123456789")

adresse = driver.find_element(By.ID, "adresse")
adresse.send_keys("123 Main St")

gouvernorat = Select(driver.find_element(By.ID, "gouvernorat"))
gouvernorat.select_by_index(1)

delegation = Select(driver.find_element(By.ID, "delegation"))
delegation.select_by_index(1)

codePostal = driver.find_element(By.ID, "codePostal")
codePostal.send_keys("1000")

montantDemande = Select(driver.find_element(By.ID, "montantDemande"))
montantDemande.select_by_index(1)

utilisationPret = Select(driver.find_element(By.ID, "utilisationPret"))
utilisationPret.select_by_index(1)

capaciteRemboursement = driver.find_element(By.ID, "capaciteRemboursement")
capaciteRemboursement.send_keys("400")

dureePret = Select(driver.find_element(By.ID, "dureePret"))
dureePret.select_by_index(1)

add_demande_submit = driver.find_element(By.ID, "add-demande-submit")
add_demande_submit.click()


input("Press Enter to close...")

driver.quit()