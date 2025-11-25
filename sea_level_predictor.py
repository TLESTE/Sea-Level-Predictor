import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df=pd.read_csv("epa-sea-level.csv")
    # Create scatter plot
    plt.figure(figsize=(10,6))
    plt.scatter(df['Year'],df['CSIRO Adjusted Sea Level'])
    # Create first line of best fit
    slope, intercept,_,_,_=linregress(df['Year'],df['CSIRO Adjusted Sea Level'])
    yea=pd.Series(range(1880,2051))
    plt.plot(yea,(intercept+slope*yea),'r')
    
    # Create second line of best 
    df_r=df[df['Year']>=2000]
    yea=pd.Series(range(2000,2051))
    slope, intercept,_,_,_=linregress(df_r['Year'],df_r['CSIRO Adjusted Sea Level'])
    plt.plot(yea,(intercept+slope*yea),'green')
    # Add labels and title 
    plt.title("Rise in Sea Level")
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.show()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()