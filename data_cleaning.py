import pandas as pd

def clean_data(df):
    df = df.dropna()
    df.columns = [col.strip().lower() for col in df.columns]
    return df

if __name__ == '__main__':
    print('Data cleaning module loaded successfully')
