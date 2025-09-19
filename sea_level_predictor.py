import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

def draw_plot():
    # Read data from file

    df = pd.read_csv('epa-sea-level.csv')
    df.head()

    # Create scatter plot

    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color="purple")
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    # Create first line of best fit

    slope, intercept, r_value, p_value, std_err = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color="purple")

    # Força a passar pelo ano 2050
    anos = np.arange(df['Year'].min(), 2051)   
    plt.plot(anos, intercept + slope * anos, 'r', label='Linha de melhor ajuste')

    # previsão
    previsao_2050 = intercept + slope * 2050
    print("Previsão para 2050:", previsao_2050)
    plt.legend()

    # Create second line of best fit

    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(df_recent['Year'], df_recent['CSIRO Adjusted Sea Level'])       

    # Cria a reta desde 2000 até 2050

    anos_recent = np.arange(2000, 2051)
    reta_2000 = intercept_recent + slope_recent * anos_recent

    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], label="Dados reais", color="purple")
    plt.plot(anos_recent, intercept_recent + slope_recent * anos_recent, 'g', label='Linha de melhor ajuste (2000-2050)')
    plt.legend()    

    # previsão a partir dos anos 2000

    previsao_2050_2000 = intercept_recent + slope_recent * 2050
    print("Previsão para 2050 (dados desde 2000):", previsao_2050_2000)

    # Add labels and title

    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()
