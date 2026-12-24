import pandas as pd
import matplotlib.pyplot as plt
import os

def load_data(path):
    return pd.read_csv(path)



def make_plots(df, out_dir="output"):      
    os.makedirs(out_dir, exist_ok=True)
    for col in df.select_dtypes(include="number").columns:
        plt.figure()
        df[col].hist()
        plt.title(col)
        plt.savefig(f"{out_dir}/{col}_hist.png")
        plt.close()

def make_boxplots(df, out_dir='output'):
    os.makedirs(out_dir, exist_ok=True)
    for col in df.select_dtypes(include='number').columns:
        plt.figure()
        df[col].plot(kind='box')
        plt.title(col)
        plt.savefig(f'{out_dir}/{col}_box.png')
        plt.close()


def run(path):
    df = load_data(path)
    make_plots(df)
    make_boxplots(df)

run("eCommerce-dataset.csv")