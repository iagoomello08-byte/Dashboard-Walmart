import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from graficos import grafico_lojas,grafico_feriado,grafico_ano,grafico_mes


st.set_page_config(
    page_title="Análise de Vendas Walmart",
    page_icon="📊",
    layout="wide"
)


def formatar_valor(valor):
    if valor >= 1_000_000_000:
        return f"EU€{valor/1_000_000_000:.2f}Bi"
    elif valor >= 1_000_000:
        return f"EU€{valor/1_000_000:.2f}Mi"
    elif valor >= 1_000:
        return f"EU€{valor/1_000:.2f}Mil"
    else:
        return f"EU€{valor:,.2f}"

#===============================
#Estilização 
#===============================
st.markdown("""
            <style>

                /*Nome dos indicadores*/
                [data-testid="stMetricLabel"] p {              
                   font-size: 35px; !important;
                }
                
                /*Valor dos indicadores*/
                [data-testid="stMetricValue"] {                
                   font-size: 35px; !important;
                   font-weight:700 !important;
                }

                /* Cards dos indicadores*/
                [data-testid="stMetric"] {
                    background-color:		#000080; 
                    border: 1px solid 	#0000CD;
                    padding:20 px;
                }

               
                              
               </style>
            """,unsafe_allow_html=True
            )



def main():

    df=pd.read_csv("Walmart_Sales.csv")
    #print(df)
    
    st.title(" Dashboard de Vendas - Walmart")
    
    st.write(
        "Análise visual das vendas das lojas Walmart"
        
        )
    
    
        #----------------------------------
        #Indicadores
        #----------------------------------
        
    faturamento_total = df["Weekly_Sales"].sum()
        
    maior_venda = df["Weekly_Sales"].max()
    
    media_vendas = df["Weekly_Sales"].mean()
       
    quantidade_lojas= (df["Store"].nunique())

    
    

    col1,col2,col3,col4 = st.columns(4)
    
    with col1:
        st.metric(
                label="💰Faturamento Total",
                value=formatar_valor(faturamento_total))

    with col2:
        st.metric(
                label="📊Média de Vendas",
                value=formatar_valor(media_vendas))

    with col3:
        st.metric(
                label="🏆Maior Venda",
                value=formatar_valor(maior_venda))

    with col4:
        st.metric(
                label=" 🏠Quantidade de Lojas",
                value=quantidade_lojas)
    
    #quantas linhas e colunas tem
    #print(df.shape)

    #quais sao as colunas
    #print(df.columns)
    
    #so as lojas 
    #print(df['Weekly_Sales'])
    
    col_g1, col_g2 = st.columns(2)
    with col_g1:
        grafico_feriado(df) 
    with col_g2:
        grafico_lojas(df)
    col_g3, col_g4 = st.columns(2)
    with col_g3:
        grafico_ano(df)
    with col_g4:
        grafico_mes(df)

    #----------------------------------
    #TÍtulo
    #----------------------------------

   






if(__name__=="__main__"):
    main()

