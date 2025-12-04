import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def load_and_clean_data(filename):
    df = pd.read_csv(filename)
    df.dropna(inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def calculate_stats(df):
    temp_mean = np.mean(df['Temperature'])
    temp_max = np.max(df['Temperature'])
    temp_min = np.min(df['Temperature'])
    temp_std = np.std(df['Temperature'])
    
    print(f"Temperature Mean: {temp_mean:.2f}")
    print(f"Temperature Max: {temp_max:.2f}")
    print(f"Temperature Min: {temp_min:.2f}")
    print(f"Temperature Std Dev: {temp_std:.2f}")

def generate_plots(df):
    plt.figure(figsize=(10, 5))
    plt.plot(df['Date'], df['Temperature'], marker='o', color='red')
    plt.title('Daily Temperature Trends')
    plt.xlabel('Date')
    plt.ylabel('Temperature (C)')
    plt.grid(True)
    plt.savefig('temperature_trend.png')
    plt.close()

    plt.figure(figsize=(10, 5))
    plt.scatter(df['Temperature'], df['Humidity'], color='green')
    plt.title('Humidity vs Temperature')
    plt.xlabel('Temperature')
    plt.ylabel('Humidity')
    plt.grid(True)
    plt.savefig('scatter_plot.png')
    plt.close()

    df['Month'] = df['Date'].dt.month_name()
    monthly_data = df.groupby('Month')['Rainfall'].sum()
    
    fig, ax = plt.subplots(figsize=(10, 5))
    monthly_data.plot(kind='bar', color='blue', ax=ax)
    ax.set_title('Total Monthly Rainfall')
    ax.set_ylabel('Rainfall (mm)')
    plt.savefig('monthly_rainfall.png')
    plt.close()

def main():
    print("Processing weather data...")
    df = load_and_clean_data('weather_data.csv')
    
    calculate_stats(df)
    generate_plots(df)
    
    df.to_csv('cleaned_weather_data.csv', index=False)
    print("Analysis complete. Files saved.")

if __name__ == "__main__":
    main()