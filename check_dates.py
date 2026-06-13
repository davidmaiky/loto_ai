"""Verificar as datas do arquivo Loto.xlsx"""
import pandas as pd

print("Verificando datas do arquivo Loto.xlsx...")
print("="*60)

df = pd.read_excel('data/Loto.xlsx')

print(f"\nTotal de linhas: {len(df)}")
print("\nÚltimas 10 datas do arquivo:")

for i in range(-10, 0):
    concurso = df.iloc[i, 0]
    data_original = df.iloc[i, 1]
    print(f"Concurso {concurso}: {data_original} (tipo: {type(data_original).__name__})")

# Testar conversão de data
print("\n" + "="*60)
print("Testando conversão de datas...")

from src.data_loader import DataLoader

loader = DataLoader()
success, msg = loader.load_file('data/Loto.xlsx')

if success:
    print(f"\n✅ {msg}")
    print("\nÚltimas 10 datas após processamento:")
    for idx, row in loader.df.tail(10).iterrows():
        print(f"Concurso {row['concurso']}: {row['data']}")
else:
    print(f"\n❌ Erro: {msg}")
