"""
Módulo de importação e processamento de dados da Lotofácil
"""
import pandas as pd
import numpy as np
from typing import Optional, Tuple
import os


class DataLoader:
    """Carrega e processa dados de resultados da Lotofácil"""
    
    def __init__(self):
        self.df = None
        self.valid_numbers = set(range(1, 26))  # Lotofácil: 1 a 25
        self.numbers_per_game = 15
        
    def load_file(self, file_path: str) -> Tuple[bool, str]:
        """
        Carrega arquivo com resultados
        
        Args:
            file_path: Caminho do arquivo (xlsx, csv ou txt)
            
        Returns:
            Tuple com (sucesso, mensagem)
        """
        try:
            extension = os.path.splitext(file_path)[1].lower()
            
            if extension == '.xlsx':
                # Ler primeiro para detectar formato
                df_test = pd.read_excel(file_path, nrows=1)
                
                # Se a primeira coluna é um número (não é header), ler sem header
                if len(df_test.columns) >= 17 and isinstance(df_test.columns[0], int):
                    # Ler sem header para não perder a primeira linha
                    self.df = pd.read_excel(file_path, header=None)
                    self.df.columns = ['concurso', 'data'] + [f'num{i}' for i in range(1, 16)]
                else:
                    self.df = pd.read_excel(file_path)
            elif extension == '.csv':
                self.df = pd.read_csv(file_path)
            elif extension == '.txt':
                # Tenta diferentes separadores
                try:
                    self.df = pd.read_csv(file_path, sep=',')
                except:
                    try:
                        self.df = pd.read_csv(file_path, sep=';')
                    except:
                        self.df = pd.read_csv(file_path, sep='\t')
            else:
                return False, f"Formato não suportado: {extension}"
            
            # Validar estrutura
            success, msg = self._validate_data()
            if not success:
                return False, msg
                
            # Processar dados
            self._process_data()
            
            return True, f"Arquivo carregado com sucesso! {len(self.df)} concursos encontrados."
            
        except Exception as e:
            return False, f"Erro ao carregar arquivo: {str(e)}"
    
    def load_from_dataframe(self, df: pd.DataFrame) -> Tuple[bool, str]:
        """
        Carrega dados de um DataFrame
        
        Args:
            df: DataFrame com os resultados
            
        Returns:
            Tuple com (sucesso, mensagem)
        """
        self.df = df.copy()
        success, msg = self._validate_data()
        if not success:
            return False, msg
        
        self._process_data()
        return True, "Dados carregados com sucesso!"
    
    def _validate_data(self) -> Tuple[bool, str]:
        """Valida a estrutura dos dados"""
        if self.df is None or self.df.empty:
            return False, "Arquivo vazio ou não carregado"
        
        # Identificar colunas de números
        number_cols = [col for col in self.df.columns 
                      if 'num' in str(col).lower() or 
                      'bola' in str(col).lower() or
                      (isinstance(col, int) and 1 <= col <= 25)]
        
        if len(number_cols) < self.numbers_per_game:
            return False, f"Formato inválido. Esperado {self.numbers_per_game} colunas de números, encontrado {len(number_cols)}"
        
        # Limpar linhas onde qualquer uma das colunas numéricas essenciais seja nula ou não-numérica
        for col in number_cols[:self.numbers_per_game]:
            self.df[col] = pd.to_numeric(self.df[col], errors='coerce')
        
        # Remover linhas que ficaram com NaN nas colunas de números (ex: rodapés, cabeçalhos sujos)
        self.df.dropna(subset=number_cols[:self.numbers_per_game], inplace=True)
        
        if self.df.empty:
            return False, "Nenhuma linha de dados válida encontrada após limpeza"
            
        # Validar valores com vetorização
        valid_set = np.array(list(self.valid_numbers))
        for col in number_cols[:self.numbers_per_game]:
            values = self.df[col]
            # Usar Pandas vectorized operations (isin) em vez de iterar linha por linha
            if not values.isin(valid_set).all():
                return False, f"Números fora do intervalo válido (1-25) na coluna {col}"
        
        return True, "Dados válidos"
    
    def _process_data(self):
        """Processa e normaliza os dados"""
        # Identificar colunas de números
        number_cols = []
        for col in self.df.columns:
            col_str = str(col).lower()
            if 'num' in col_str or 'bola' in col_str or (isinstance(col, int) and 1 <= col <= 25):
                number_cols.append(col)
        
        # Pegar apenas as primeiras 15 colunas de números
        number_cols = number_cols[:self.numbers_per_game]
        
        # Criar DataFrame normalizado
        self.df['numbers'] = self.df[number_cols].values.tolist()
        
        # Converter para int e ordenar
        self.df['numbers'] = self.df['numbers'].apply(
            lambda x: sorted([int(n) for n in x])
        )
        
        # Renomear colunas comuns para padronizar se existirem
        col_map = {}
        for col in self.df.columns:
            if str(col).lower() == 'concurso':
                col_map[col] = 'concurso'
            elif str(col).lower() in ['data', 'data sorteio', 'datasorteio']:
                col_map[col] = 'data'
        
        if col_map:
            self.df.rename(columns=col_map, inplace=True)

        # Adicionar coluna de concurso se não existir
        if 'concurso' not in self.df.columns:
            self.df['concurso'] = range(1, len(self.df) + 1)
        
        # Converter data se existir
        if 'data' in self.df.columns:
            try:
                # Tentar formato brasileiro primeiro (dd/mm/yyyy)
                self.df['data'] = pd.to_datetime(self.df['data'], format='%d/%m/%Y', errors='coerce')
                
                # Se ainda tiver NaT, tentar outros formatos
                if self.df['data'].isna().any():
                    mask = self.df['data'].isna()
                    self.df.loc[mask, 'data'] = pd.to_datetime(
                        self.df.loc[mask, 'data'], 
                        errors='coerce',
                        dayfirst=True  # Prioriza dia antes do mês
                    )
            except:
                pass
    
    def get_all_numbers(self) -> np.ndarray:
        """Retorna todos os números sorteados (flat array)"""
        if self.df is None:
            return np.array([])
        
        all_nums = []
        for numbers in self.df['numbers']:
            all_nums.extend(numbers)
        
        return np.array(all_nums)
    
    def get_draws(self) -> list:
        """Retorna lista de todos os sorteios"""
        if self.df is None:
            return []
        
        return self.df['numbers'].tolist()
    
    def get_last_n_draws(self, n: int) -> list:
        """Retorna os últimos N sorteios"""
        if self.df is None:
            return []
        
        return self.df['numbers'].tail(n).tolist()
    
    def get_dataframe(self) -> Optional[pd.DataFrame]:
        """Retorna o DataFrame processado"""
        return self.df
    
    def get_stats(self) -> dict:
        """Retorna estatísticas básicas dos dados"""
        if self.df is None:
            return {}
        
        return {
            'total_concursos': len(self.df),
            'primeiro_concurso': self.df['concurso'].min() if 'concurso' in self.df.columns else None,
            'ultimo_concurso': self.df['concurso'].max() if 'concurso' in self.df.columns else None,
            'data_inicio': self.df['data'].min() if 'data' in self.df.columns else None,
            'data_fim': self.df['data'].max() if 'data' in self.df.columns else None,
        }
