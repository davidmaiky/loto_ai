"""Teste de importação do arquivo Loto.xlsx"""
from src.data_loader import DataLoader

print("Testando importação do arquivo Loto.xlsx...")
print("="*60)

loader = DataLoader()
success, msg = loader.load_file('data/Loto.xlsx')

print(f"\nSucesso: {success}")
print(f"Mensagem: {msg}")

if success:
    print(f"\nTotal de concursos: {len(loader.df)}")
    print(f"\nPrimeiros 5 jogos:")
    for idx, row in loader.df.head(5).iterrows():
        print(f"Concurso {row['concurso']}: {row['numbers']}")
    
    print(f"\nÚltimos 5 jogos:")
    for idx, row in loader.df.tail(5).iterrows():
        print(f"Concurso {row['concurso']}: {row['numbers']}")
    
    print(f"\n✅ Arquivo importado com sucesso!")
else:
    print(f"\n❌ Erro ao importar arquivo")
