#Logica de programação

#0 - Entender o problema

#1 - percorrer os arquivos da pasta com as bases de dados

import os
import pandas as pd

listaBase = os.listdir("materiais/dados")

tabelaTotal = pd.DataFrame()

#2 - importação das bases
for arquivo in listaBase:
    if "vendas" in arquivo.lower(): #.lower formata todas as letras do diretorio para letras minusculas
        #importação 
        #variavel recebe o resultado da leitura de csv realizada pelo Pandas no diretorio informado
        venda = pd.read_csv(f"materiais/dados/{arquivo}")

        #define tabela total é igual a junção da mesma com as bases de dados na tabela venda, ignorando os indices de cada uma
        tabelaTotal = pd.concat([tabelaTotal, venda], ignore_index = True)

#print("")

#for arquivo in listaBase:
 #   if "Devolucoes" in arquivo:
        #importação
        #variavel recebe o resultado da leitura de csv realizada pelo Pandas no diretorio informado
        devolucao = pd.read_csv(f"materiais/dados/{arquivo}")
        #printa a tabela completa
   #     print(devolucao)
    #    print("")

print (tabelaTotal)

#3 - tratamento e compilação das bases

#4 - calcular variaveis da base

#5 - calcular produto que mais faturou

#6 - calcular loja que mais vendeu em faturamento