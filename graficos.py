import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



#gráfico top 5 lojas

def grafico_lojas(df):
    somar_vendas_lojas=df.groupby('Store')['Weekly_Sales'].sum()
    print(somar_vendas_lojas)

    #crescente
    top5_lojas=somar_vendas_lojas.sort_values(ascending=False).head(5)

    #decrescente
    #top5_lojas=somar_vendas_lojas.sort_values(ascending=True).tail(5)

    lojas=top5_lojas

    lojas=top5_lojas.index.astype(str)
    vendas=top5_lojas.values

    plt.bar(lojas,vendas,color='blue')
    plt.title("Top 5 Lojas com Mais Vendas")
    plt.xlabel("Lojas")
    plt.ylabel("Faturamento(US$)")
    plt.grid(axis="y" , alpha=0.6)
    st.pyplot(plt.gcf()) #mostra o fráfico dentro do Streamlit.
    plt.close()#fechar o grafico 

def grafico_feriado(df):
    somar_vendas=df.groupby('Holiday_Flag')['Weekly_Sales'].sum()
    print(somar_vendas)
    valores=[somar_vendas[0], somar_vendas[1]]
    print(valores)
    nomes=["Com feriado","Sem feriado"]

    plt.pie(
        valores,
        labels=nomes,
        autopct="%1.1f%%",
        colors=["green","tomato"]
    )

    plt.title("Vendas em Semanas com Feriados")

    st.pyplot(plt.gcf())
    plt.close()
    
def grafico_ano(df):

    #converter a coluna Date para data
    df["Date"] = pd.to_datetime( df ["Date"], format="%d-%m-%Y")

    print(df["Date"])

    #criando coluna ano
    df["Ano"] = df ["Date"].dt.year

    print (df["Ano"])

    #Somar as vendas por ano
    vendas_ano = df.groupby("Ano")["Weekly_Sales"].sum()

    anos=vendas_ano.index
    valores = vendas_ano.values

    plt.plot(
        anos,
        valores,
        color="blue",
        marker="o",
        label="Vendas"
    )
    plt.title("Evoluçao das Vendas por Ano")
    plt.xlabel("Ano")
    plt.ylabel("Faturamento (EU€)")

    plt.xticks(anos)
    plt.legend()

    st.pyplot(plt.gcf())
    plt.close()

def grafico_mes(df):
    #converter a coluna Date para data
    df["Date"]=pd.to_datetime (df["Date"],format ="%d-%m-%Y")

    #criando coluna mes
    df["Mes"]=df["Date"].dt.month

    #criando coluna ano
    df["Ano"]=df["Date"].dt.year

    #Agrupar as vendas por mes e ano
    vendas = df.groupby(["Mes","Ano"])["Weekly_Sales"].sum()

    print(vendas)
    
    #Separar as vendas de cada ano
    vendas_2010 = []
    vendas_2011 = []
    vendas_2012 = []

    #dentro das listas de cada ano, preencher com as informacoes dos 12 meses
    for mes in range(1,13):

        for ano, lista in[
            (2010,vendas_2010),
            (2011,vendas_2011),
            (2012,vendas_2012)
        ]:
            if (mes,ano) in vendas.index:
                lista.append(vendas[mes,ano])
            else:
                lista.append(0)


    meses=np.arange(12)
    largura=0.25

    #criar gráfico de barras forizontais
    plt.barh(meses - largura, vendas_2010 , largura, label="2010", color="green")
    plt.barh(meses , vendas_2011 , largura, label="2011", color="blue")
    plt.barh(meses + largura, vendas_2012 , largura, label="2012", color="red")

    nome_meses=["Jan","Fev","Mar","Abr","Mai","Jun","Jul","Ago","Set","Out","Nov","Dez",]

    plt.yticks(meses,nome_meses)
    plt.title("Vendas Mensais por Ano")
    plt.xlabel("Faturamento(EU€)")
    plt.ylabel("Meses")
    plt.legend()

    st.pyplot(plt.gcf())
    plt.close()

