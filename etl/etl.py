import os
import pandas as pd
import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"  
DOWNLOAD_PATH = "./data"
TRANSFORM_PATH = "./transform"

os.makedirs(DOWNLOAD_PATH, exist_ok=True)
os.makedirs(TRANSFORM_PATH, exist_ok=True)


def extract():
    print("[EXTRACT] Buscando dados da API pública...")
    response = requests.get(API_URL)

    if response.status_code != 200:
        raise Exception(f"Erro ao consumir API: {response.status_code}")

    data = response.json()
    df = pd.DataFrame(data)

    print(f"[EXTRACT] {len(df)} registros carregados")
    return df


def transform(df):
    print("[TRANSFORM] Aplicando transformações...")

    # renomear colunas
    df = df.rename(columns={
        'userId': 'user_id',
        'id': 'post_id'
    })

    # criar nova coluna (tamanho do título)
    df['title_length'] = df['title'].apply(len)

    # filtrar apenas títulos maiores que 20 caracteres
    df = df[df['title_length'] > 20]

    print("[TRANSFORM] Transformações concluídas")
    return df


def load(df):
    output_file = os.path.join(TRANSFORM_PATH, "posts_cleaned.csv")
    df.to_csv(output_file, index=False)
    print(f"[LOAD] Dados salvos em: {output_file}")

def run_etl():
    df = extract()
    df = transform(df)
    load(df)
    print("[ETL] Processo finalizado com sucesso!")


if __name__ == "__main__":
    run_etl()

