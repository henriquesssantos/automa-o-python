import pyautogui
import time 

#Estrura do codigo: pensar o que o humano faria.
# 1- Entrar no sistema
# 2- fazer login
# 3- Abrir a base de dados
# 4- Cadastrar o produto
# 5 repetição

#passo 1: Entrar no sistema

pyautogui.PAUSE = 0.5 #Tempo a ser aguardado entre cada comando
#forma para otimizar informações que seram repetidas dentro do codigo, alem de facilitar manutenção.
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.press("win") #Press = pressionar tecla humanamente qualquer tecla alem de numeros ou em caso de atalho, hotkey invés de press.
pyautogui.write("chorme") #Digitar o que estiver dentro dos parenteses.
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")

time.sleep(2) #Esperar até executar o proximo comando.

#Passo 2: Fazer login.

#automaçaõ para encontrar o ponto de click

#timadmin123456e.sleep (5)     #Tempo até executar o comando.
#print(pyautogui.position())    #O parenteses duplos faz com que se converta para X,Y.

pyautogui.click(x=496, y=383) #Posição onde o mouse irá selecionar 
pyautogui.write("henriquepome@gmail.com")
pyautogui.press("tab") #ir para o proximo campo.
pyautogui.write("admin123456")
pyautogui.press("enter")

time.sleep (2)

#Passo 3: Procurar dados

#Pacote para ler banco de dados de diversos formar, excell, csv, sql...
#pip install pandas

import pandas

#importar arquivo para dentro do codigo

Tabela = pandas.read_csv("produtos.csv")
#tabela = banco de dados, sendo "tabela" uma variavel personalizavel.
#read = ler a tabela

#passo 4: cadastrar o produto

for linha in Tabela.index:
    #codigo
    codigo = Tabela.loc[linha, "codigo"] 
    #para localizar algo dentro de uma tabela no py uso tabela.loc, linha (reader trata em formação de linhas) e aponto o nome exato da coluna, ex "codigo"
    
    pyautogui.click(x=584, y=254) #selecionar primerio campo.
    pyautogui.write(codigo) #codigo = localização da coluna desejada na tabela.
    pyautogui.press("tab")

    #marca
    marca = Tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    #tipo
    tipo = Tabela.loc[linha, "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    #cateoria
    categoria = str(Tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    #preço
    preco_unitario = str(Tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    #custo
    custo = str(Tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    #obs
    obs = str(Tabela.loc[linha, "obs"])

    if obs != "nan": 
        pyautogui.write(obs)
        #Apenas irá escrever a informação se a mesma for diferente de "nan"
    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(5000)



