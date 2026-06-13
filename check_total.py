"""Verificar o total de concursos no arquivo Loto.xlsx"""
import pandas as pd

print("Verificando total de concursos...")
print("="*60)

# Ler o arquivo bruto
df = pd.read_excel('data/Loto.xlsx')

print(f"\n📊 Leitura padrão do pandas:")
print(f"   Total de linhas: {len(df)}")
print(f"   Colunas: {df.columns.tolist()}")

print(f"\n🔍 Primeira linha (índice 0):")
print(f"   Concurso: {df.iloc[0, 0]}")
print(f"   Data: {df.iloc[0, 1]}")
print(f"   Números: {df.iloc[0, 2:17].tolist()}")

print(f"\n🔍 Última linha (índice {len(df)-1}):")
print(f"   Concurso: {df.iloc[-1, 0]}")
print(f"   Data: {df.iloc[-1, 1]}")
print(f"   Números: {df.iloc[-1, 2:17].tolist()}")

# Verificar se a primeira linha do arquivo é o concurso 1
print("\n" + "="*60)
print("Testando leitura sem header...")

df_no_header = pd.read_excel('data/Loto.xlsx', header=None)
print(f"\n📊 Leitura sem header:")
print(f"   Total de linhas: {len(df_no_header)}")

print(f"\n🔍 Primeira linha (índice 0) - deve ser o concurso 1:")
print(f"   Valores: {df_no_header.iloc[0].tolist()}")

print(f"\n🔍 Última linha (índice {len(df_no_header)-1}):")
print(f"   Valores: {df_no_header.iloc[-1].tolist()}")

print("\n" + "="*60)
print(f"\n✅ O arquivo tem {len(df_no_header)} linhas no total")
print(f"   Primeira linha: Concurso {df_no_header.iloc[0, 0]}")
print(f"   Última linha: Concurso {df_no_header.iloc[-1, 0]}")
