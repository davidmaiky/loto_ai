"""
Módulo de análise estatística e identificação de padrões
"""
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple
from collections import Counter, defaultdict
from itertools import combinations


class LotofacilAnalyzer:
    """Analisa padrões e estatísticas dos resultados da Lotofácil"""
    
    def __init__(self, data_loader):
        self.data_loader = data_loader
        self.valid_numbers = list(range(1, 26))
    
    def get_frequency_analysis(self) -> pd.DataFrame:
        """Analisa a frequência de cada número"""
        all_numbers = self.data_loader.get_all_numbers()
        
        if len(all_numbers) == 0:
            return pd.DataFrame()
        
        # Contar frequências
        frequency = Counter(all_numbers)
        
        # Criar DataFrame
        df = pd.DataFrame([
            {
                'numero': num,
                'frequencia': frequency.get(num, 0),
                'percentual': (frequency.get(num, 0) / len(all_numbers)) * 100
            }
            for num in self.valid_numbers
        ])
        
        df = df.sort_values('frequencia', ascending=False).reset_index(drop=True)
        
        return df
    
    def get_hot_cold_numbers(self, hot_threshold: int = 10, cold_threshold: int = 10) -> Dict:
        """
        Identifica números quentes (mais frequentes) e frios (menos frequentes)
        
        Args:
            hot_threshold: Quantos números quentes retornar
            cold_threshold: Quantos números frios retornar
        """
        freq_df = self.get_frequency_analysis()
        
        if freq_df.empty:
            return {'hot': [], 'cold': [], 'neutral': []}
        
        hot_numbers = freq_df.head(hot_threshold)['numero'].tolist()
        cold_numbers = freq_df.tail(cold_threshold)['numero'].tolist()
        neutral_numbers = [n for n in self.valid_numbers 
                          if n not in hot_numbers and n not in cold_numbers]
        
        return {
            'hot': hot_numbers,
            'cold': cold_numbers,
            'neutral': neutral_numbers
        }
    
    def get_delay_analysis(self) -> pd.DataFrame:
        """Analisa o atraso (delay) de cada número"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return pd.DataFrame()
        
        # Calcular último sorteio e atraso para cada número
        last_appearance = {}
        delays = defaultdict(list)
        
        for idx, draw in enumerate(draws):
            for num in self.valid_numbers:
                if num in draw:
                    if num in last_appearance:
                        delay = idx - last_appearance[num]
                        delays[num].append(delay)
                    last_appearance[num] = idx
        
        # Calcular atraso atual
        total_draws = len(draws)
        current_delay = {}
        for num in self.valid_numbers:
            if num in last_appearance:
                current_delay[num] = total_draws - 1 - last_appearance[num]
            else:
                current_delay[num] = total_draws
        
        # Criar DataFrame
        df = pd.DataFrame([
            {
                'numero': num,
                'atraso_atual': current_delay[num],
                'atraso_medio': np.mean(delays[num]) if delays[num] else 0,
                'atraso_maximo': max(delays[num]) if delays[num] else current_delay[num],
                'ultimo_sorteio': last_appearance.get(num, 0)
            }
            for num in self.valid_numbers
        ])
        
        df = df.sort_values('atraso_atual', ascending=False).reset_index(drop=True)
        
        return df
    
    def get_pair_analysis(self, top_n: int = 20) -> pd.DataFrame:
        """Analisa pares de números mais frequentes"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return pd.DataFrame()
        
        # Contar pares
        pair_counter = Counter()
        for draw in draws:
            pairs = combinations(draw, 2)
            pair_counter.update(pairs)
        
        # Criar DataFrame
        df = pd.DataFrame([
            {
                'par': f"{pair[0]}-{pair[1]}",
                'num1': pair[0],
                'num2': pair[1],
                'frequencia': count
            }
            for pair, count in pair_counter.most_common(top_n)
        ])
        
        return df
    
    def get_sequence_analysis(self) -> Dict:
        """Analisa sequências consecutivas"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return {}
        
        sequence_counts = Counter()
        
        for draw in draws:
            sorted_draw = sorted(draw)
            consecutive = 0
            max_consecutive = 0
            
            for i in range(1, len(sorted_draw)):
                if sorted_draw[i] == sorted_draw[i-1] + 1:
                    consecutive += 1
                    max_consecutive = max(max_consecutive, consecutive + 1)
                else:
                    consecutive = 0
            
            sequence_counts[max_consecutive] += 1
        
        return dict(sequence_counts)
    
    def get_odd_even_analysis(self) -> pd.DataFrame:
        """Analisa distribuição de números pares e ímpares"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return pd.DataFrame()
        
        distribution = []
        
        for draw in draws:
            odd_count = sum(1 for n in draw if n % 2 == 1)
            even_count = 15 - odd_count
            distribution.append({
                'pares': even_count,
                'impares': odd_count
            })
        
        df = pd.DataFrame(distribution)
        
        # Contar frequências de cada combinação
        freq = df.groupby(['pares', 'impares']).size().reset_index(name='frequencia')
        freq = freq.sort_values('frequencia', ascending=False).reset_index(drop=True)
        freq['percentual'] = (freq['frequencia'] / len(draws)) * 100
        
        return freq
    
    def get_column_analysis(self) -> pd.DataFrame:
        """
        Analisa distribuição por colunas (1-5, 6-10, 11-15, 16-20, 21-25)
        """
        draws = self.data_loader.get_draws()
        
        if not draws:
            return pd.DataFrame()
        
        columns = {
            'coluna_1_5': (1, 5),
            'coluna_6_10': (6, 10),
            'coluna_11_15': (11, 15),
            'coluna_16_20': (16, 20),
            'coluna_21_25': (21, 25)
        }
        
        distribution = []
        
        for draw in draws:
            row = {}
            for col_name, (start, end) in columns.items():
                count = sum(1 for n in draw if start <= n <= end)
                row[col_name] = count
            distribution.append(row)
        
        df = pd.DataFrame(distribution)
        
        # Estatísticas por coluna
        stats = pd.DataFrame({
            'coluna': df.columns,
            'media': df.mean().values,
            'mediana': df.median().values,
            'min': df.min().values,
            'max': df.max().values
        })
        
        return stats

    def get_sum_analysis(self) -> Dict:
        """Analisa a soma dos números sorteados"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return {}
            
        sums = [sum(draw) for draw in draws]
        
        return {
            'min': min(sums),
            'max': max(sums),
            'media': np.mean(sums),
            'mediana': np.median(sums),
            'desvio_padrao': np.std(sums)
        }
    
    def get_primes_analysis(self) -> pd.DataFrame:
        """Analisa a quantidade de números primos por sorteio"""
        draws = self.data_loader.get_draws()
        
        if not draws:
            return pd.DataFrame()
            
        primes = {2, 3, 5, 7, 11, 13, 17, 19, 23}
        
        primes_count = []
        for draw in draws:
            count = sum(1 for n in draw if n in primes)
            primes_count.append(count)
            
        counter = Counter(primes_count)
        
        df = pd.DataFrame([
            {
                'qtd_primos': qtd,
                'frequencia': count,
                'percentual': (count / len(draws)) * 100
            }
            for qtd, count in counter.most_common()
        ])
        
        return df.sort_values('qtd_primos')
    
    def get_repeating_numbers_analysis(self) -> pd.DataFrame:
        """Analisa números repetidos do sorteio anterior"""
        draws = self.data_loader.get_draws()
        
        if len(draws) < 2:
            return pd.DataFrame()
            
        repeats_count = []
        
        for i in range(1, len(draws)):
            current = set(draws[i])
            previous = set(draws[i-1])
            repeats = len(current.intersection(previous))
            repeats_count.append(repeats)
            
        counter = Counter(repeats_count)
        
        df = pd.DataFrame([
            {
                'qtd_repetidos': qtd,
                'frequencia': count,
                'percentual': (count / len(repeats_count)) * 100
            }
            for qtd, count in counter.most_common()
        ])
        
        return df.sort_values('qtd_repetidos')
    
    def get_summary_statistics(self) -> Dict:
        """Retorna um resumo de todas as estatísticas"""
        freq_df = self.get_frequency_analysis()
        delay_df = self.get_delay_analysis()
        hot_cold = self.get_hot_cold_numbers()
        odd_even = self.get_odd_even_analysis()
        
        summary = {
            'total_sorteios': len(self.data_loader.get_draws()),
            'numero_mais_frequente': freq_df.iloc[0]['numero'] if not freq_df.empty else None,
            'numero_menos_frequente': freq_df.iloc[-1]['numero'] if not freq_df.empty else None,
            'maior_atraso_atual': delay_df.iloc[0]['numero'] if not delay_df.empty else None,
            'numeros_quentes': hot_cold['hot'][:5],
            'numeros_frios': hot_cold['cold'][:5],
            'numeros_frios': hot_cold['cold'][:5],
            'distribuicao_par_impar_comum': None,
            'media_soma': None,
            'media_primos': None,
            'media_repetidos': None
        }
        
        # Adicionar novas estatísticas ao resumo
        sum_stats = self.get_sum_analysis()
        if sum_stats:
            summary['media_soma'] = f"{sum_stats['media']:.1f}"
            
        primes_df = self.get_primes_analysis()
        if not primes_df.empty:
            most_common_primes = primes_df.iloc[0]['qtd_primos'] # Já está sort by sorted? Não, most_common é por frequencia antes de dataframe
            # Correção: O get_primes_analysis retorna ordenado por qtd_primos no return final.
            # Precisamos do mais frequente.
            most_common_primes = primes_df.sort_values('frequencia', ascending=False).iloc[0]['qtd_primos']
            summary['media_primos'] = int(most_common_primes)
            
        repeats_df = self.get_repeating_numbers_analysis()
        if not repeats_df.empty:
            most_common_repeats = repeats_df.sort_values('frequencia', ascending=False).iloc[0]['qtd_repetidos']
            summary['media_repetidos'] = int(most_common_repeats)
        
        if not odd_even.empty:
            most_common = odd_even.iloc[0]
            summary['distribuicao_par_impar_comum'] = f"{int(most_common['pares'])} pares / {int(most_common['impares'])} ímpares"
        
        return summary
    
    def get_probability_weights(self) -> Dict[int, float]:
        """
        Calcula pesos de probabilidade para cada número baseado em múltiplos fatores
        """
        freq_df = self.get_frequency_analysis()
        delay_df = self.get_delay_analysis()
        
        if freq_df.empty or delay_df.empty:
            return {n: 1.0 for n in self.valid_numbers}
        
        # Normalizar frequências (0-1)
        max_freq = freq_df['frequencia'].max()
        freq_weights = {
            row['numero']: row['frequencia'] / max_freq 
            for _, row in freq_df.iterrows()
        }
        
        # Normalizar atrasos (inversamente proporcional)
        max_delay = delay_df['atraso_atual'].max()
        delay_weights = {
            row['numero']: 1 - (row['atraso_atual'] / max_delay) if max_delay > 0 else 0.5
            for _, row in delay_df.iterrows()
        }
        
        # Combinar pesos (média ponderada)
        combined_weights = {}
        for num in self.valid_numbers:
            freq_w = freq_weights.get(num, 0.5)
            delay_w = delay_weights.get(num, 0.5)
            combined_weights[num] = (freq_w * 0.6) + (delay_w * 0.4)
        
        return combined_weights
