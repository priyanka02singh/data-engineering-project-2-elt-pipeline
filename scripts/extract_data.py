import pandas as pd 
def extract():
    url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
    df = pd.read_csv(url) 
    df.to_csv("data/raw_data.csv", index=False)

if __name__ == "__main__":
    extract()
