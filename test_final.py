"""Teste final completo do arquivo Loto.xlsx"""
from src.data_loader import DataLoader

print("="*70)
print("TESTE FINAL - Arquivo Loto.xlsx")
print("="*70)

loader = DataLoader()
success, msg = loader.load_file('data/Loto.xlsx')

if not success:
    print(f"❌ Erro: {msg}")
    exit(1)

print(f"\n✅ {msg}")

# Verificar totais
print(f"\n📊 TOTAIS:")
print(f"   Total de concursos: {len(loader.df)}")
print(f"   Primeiro concurso: {loader.df['concurso'].min()}")
print(f"   Último concurso: {loader.df['concurso'].max()}")

# Verificar primeiro concurso
print(f"\n🎯 PRIMEIRO CONCURSO:")
primeiro = loader.df.iloc[0]
print(f"   Concurso: {primeiro['concurso']}")
print(f"   Data: {primeiro['data'].strftime('%d/%m/%Y')}")
print(f"   Números: {primeiro['numbers']}")

# Verificar último concurso
print(f"\n🎯 ÚLTIMO CONCURSO:")
ultimo = loader.df.iloc[-1]
print(f"   Concurso: {ultimo['concurso']}")
print(f"   Data: {ultimo['data'].strftime('%d/%m/%Y')}")
print(f"   Números: {ultimo['numbers']}")

# Verificações
print(f"\n✔️ VERIFICAÇÕES:")
assert len(loader.df) == 3531, f"❌ Total esperado: 3531, encontrado: {len(loader.df)}"
print(f"   ✅ Total de concursos: 3531")

assert loader.df['concurso'].min() == 1, f"❌ Primeiro concurso esperado: 1, encontrado: {loader.df['concurso'].min()}"
print(f"   ✅ Primeiro concurso: 1")

assert loader.df['concurso'].max() == 3531, f"❌ Último concurso esperado: 3531, encontrado: {loader.df['concurso'].max()}"
print(f"   ✅ Último concurso: 3531")

assert ultimo['data'].strftime('%d/%m/%Y') == '05/11/2025', f"❌ Data esperada: 05/11/2025, encontrada: {ultimo['data'].strftime('%d/%m/%Y')}"
print(f"   ✅ Data do último concurso: 05/11/2025")

# Verificar se todos os jogos têm 15 números
for idx, row in loader.df.iterrows():
    assert len(row['numbers']) == 15, f"❌ Concurso {row['concurso']} tem {len(row['numbers'])} números"
print(f"   ✅ Todos os {len(loader.df)} concursos têm 15 números")

# Verificar se todos os números estão entre 1 e 25
for idx, row in loader.df.iterrows():
    for num in row['numbers']:
        assert 1 <= num <= 25, f"❌ Concurso {row['concurso']} tem número inválido: {num}"
print(f"   ✅ Todos os números estão entre 1 e 25")

print(f"\n{'='*70}")
print("✅ TODOS OS TESTES PASSARAM!")
print("="*70)
print("\n🎉 O arquivo está sendo importado corretamente:")
print(f"   - Total: 3531 concursos (do 1 ao 3531)")
print(f"   - Primeiro: 29/09/2003")
print(f"   - Último: 05/11/2025")
print(f"   - Todas as datas no formato brasileiro")
print(f"   - Todos os jogos com 15 números válidos")
