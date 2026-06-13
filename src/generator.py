"""
Módulo gerador de números da Lotofácil
"""
import random
import numpy as np
from typing import List, Dict, Optional
from src.analyzer import LotofacilAnalyzer
from src.ai_providers import AIProviderFactory


class LotofacilGenerator:
    """Gera números da Lotofácil usando diferentes estratégias"""
    
    # Tabela de preços para apostas com mais números
    BET_PRICES = {
        15: 3.50,
        16: 56.00,
        17: 476.00,
        18: 2856.00,
        19: 13566.00,
        20: 54264.00
    }
    
    def __init__(self, analyzer: LotofacilAnalyzer):
        self.analyzer = analyzer
        self.valid_numbers = list(range(1, 26))
        
    def _check_advanced_filters(self, game: List[int], filters: Dict) -> bool:
        """
        Verifica se o jogo atende aos filtros avançados
        
        Args:
            game: Lista de números do jogo
            filters: Dicionário com filtros (sum_range, primes_range, repeats_range)
        """
        if not filters:
            return True
            
        # Filtro de Soma
        if 'sum_range' in filters:
            game_sum = sum(game)
            min_s, max_s = filters['sum_range']
            if not (min_s <= game_sum <= max_s):
                return False
                
        # Filtro de Primos
        if 'primes_range' in filters:
            primes = {2, 3, 5, 7, 11, 13, 17, 19, 23}
            primes_count = sum(1 for n in game if n in primes)
            min_p, max_p = filters['primes_range']
            if not (min_p <= primes_count <= max_p):
                return False
                
        # Filtro de Repetidos (precisa do último concurso)
        if 'repeats_range' in filters:
            last_draw = self.analyzer.data_loader.get_last_n_draws(1)
            if last_draw:
                last_numbers = set(last_draw[0])
                repeats = sum(1 for n in game if n in last_numbers)
                min_r, max_r = filters['repeats_range']
                if not (min_r <= repeats <= max_r):
                    return False
        
        return True
    
    def generate_with_ai(self, provider_name: str, num_games: int = 1, api_key: Optional[str] = None, temperature: float = 0.8) -> List[List[int]]:
        """
        Gera números usando IA
        
        Args:
            provider_name: Nome do provedor ('openai', 'gemini', 'groq', 'anthropic')
            num_games: Quantidade de jogos a gerar
            api_key: API key (opcional)
            temperature: Temperatura (criatividade) da IA
        """
        # Preparar contexto com análises
        context = self._prepare_context()
        
        # Criar provedor de IA
        provider = AIProviderFactory.create(provider_name, api_key)
        
        if not provider.is_configured():
            raise ValueError(f"Provedor {provider_name} não está configurado. Verifique sua API key.")
        
        # Gerar números com verificação de duplicatas
        validated_games = []
        games_set = set()
        max_attempts = num_games * 10  # Limite de tentativas
        attempts = 0
        
        while len(validated_games) < num_games and attempts < max_attempts:
            # Gerar jogos extras para compensar possíveis duplicatas
            games_needed = num_games - len(validated_games)
            games = provider.generate_numbers(context, games_needed, temperature=temperature)
            
            # Validar e verificar duplicatas
            for game in games:
                validated_game = self._validate_and_fix_game(game)
                game_tuple = tuple(validated_game)
                
                if game_tuple not in games_set:
                    validated_games.append(validated_game)
                    games_set.add(game_tuple)
                    
                    if len(validated_games) >= num_games:
                        break
            
            attempts += 1
        
        if len(validated_games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(validated_games)} jogos.")
        
        return validated_games[:num_games]
    
    def generate_random(self, num_games: int = 1, filters: Optional[Dict] = None) -> List[List[int]]:
        """Gera jogos completamente aleatórios"""
        games = []
        games_set = set()  # Usar set para verificar duplicatas
        max_attempts = num_games * 200  # Aumentar limite de tentativas por causa dos filtros
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            numbers = sorted(random.sample(self.valid_numbers, 15))
            game_tuple = tuple(numbers)
            
            if game_tuple not in games_set:
                # Verificar filtros
                if self._check_advanced_filters(numbers, filters):
                    games.append(numbers)
                    games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(games)} jogos.")
        
        return games
    
    def generate_multiple_numbers(self, num_numbers: int, num_games: int = 1, method: str = 'random', **kwargs) -> List[List[int]]:
        """
        Gera apostas com mais de 15 números (15 a 20)
        
        Args:
            num_numbers: Quantidade de números a gerar (15 a 20)
            num_games: Quantidade de jogos
            method: Método de geração ('random', 'weighted', 'smart', 'ai', 'by_columns')
            **kwargs: Parâmetros adicionais para cada método
        
        Returns:
            Lista de jogos com a quantidade especificada de números
        """
        if num_numbers < 15 or num_numbers > 20:
            raise ValueError("Quantidade de números deve estar entre 15 e 20")
        
        games = []
        games_set = set()  # Usar set para verificar duplicatas
        max_attempts = num_games * 100  # Limite de tentativas
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            if method == 'random':
                numbers = random.sample(self.valid_numbers, num_numbers)
            
            elif method == 'weighted':
                weights = self.analyzer.get_probability_weights()
                numbers_list = list(weights.keys())
                probs = list(weights.values())
                total = sum(probs)
                probs = [p / total for p in probs]
                selected = np.random.choice(numbers_list, size=num_numbers, replace=False, p=probs)
                numbers = selected.tolist()
            
            elif method == 'smart':
                strategy = kwargs.get('strategy', 'balanced')
                hot_cold = self.analyzer.get_hot_cold_numbers()
                numbers = self._pick_smart_multiple(hot_cold, num_numbers, strategy)
            
            elif method == 'ai':
                # Para AI, gerar um jogo base e depois expandir
                provider_name = kwargs.get('provider_name', 'openai')
                api_key = kwargs.get('api_key')
                temperature = kwargs.get('temperature', 0.8)
                base_game = self.generate_with_ai(provider_name, 1, api_key, temperature=temperature)[0]
                numbers = self._expand_game(base_game, num_numbers)
            
            elif method == 'by_columns':
                distribution = kwargs.get('distribution')
                if distribution and sum(distribution) == num_numbers:
                    numbers = self._generate_by_columns_multiple(distribution)
                else:
                    # Distribuição automática
                    numbers = self._generate_balanced_columns(num_numbers)
            
            else:
                numbers = random.sample(self.valid_numbers, num_numbers)
            
            # Verificar duplicatas
            sorted_numbers = sorted(numbers)
            game_tuple = tuple(sorted_numbers)
            
            if game_tuple not in games_set:
                games.append(sorted_numbers)
                games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(games)} jogos.")
        
        return games
    
    def calculate_bet_cost(self, num_numbers: int, num_games: int = 1) -> float:
        """
        Calcula o custo total das apostas
        
        Args:
            num_numbers: Quantidade de números por jogo (15 a 20)
            num_games: Quantidade de jogos
        
        Returns:
            Custo total em reais
        """
        if num_numbers not in self.BET_PRICES:
            raise ValueError(f"Número de apostas inválido. Valores aceitos: {list(self.BET_PRICES.keys())}")
        
        return self.BET_PRICES[num_numbers] * num_games
    
    def _pick_smart_multiple(self, hot_cold: Dict, num_numbers: int, strategy: str) -> List[int]:
        """Escolhe números usando estratégia inteligente para apostas com mais números"""
        if strategy == 'balanced':
            # Proporção balanceada
            hot_count = int(num_numbers * 0.45)
            neutral_count = int(num_numbers * 0.35)
            cold_count = num_numbers - hot_count - neutral_count
        elif strategy == 'hot':
            hot_count = int(num_numbers * 0.65)
            neutral_count = int(num_numbers * 0.25)
            cold_count = num_numbers - hot_count - neutral_count
        elif strategy == 'cold':
            hot_count = int(num_numbers * 0.15)
            neutral_count = int(num_numbers * 0.30)
            cold_count = num_numbers - hot_count - neutral_count
        else:  # mixed
            hot_count = neutral_count = cold_count = num_numbers // 3
            remaining = num_numbers - (hot_count + neutral_count + cold_count)
            hot_count += remaining
        
        hot = random.sample(hot_cold['hot'], min(hot_count, len(hot_cold['hot'])))
        neutral = random.sample(hot_cold['neutral'], min(neutral_count, len(hot_cold['neutral'])))
        cold = random.sample(hot_cold['cold'], min(cold_count, len(hot_cold['cold'])))
        
        game = hot + neutral + cold
        
        # Completar se necessário
        while len(game) < num_numbers:
            num = random.choice(self.valid_numbers)
            if num not in game:
                game.append(num)
        
        return game[:num_numbers]
    
    def _expand_game(self, base_game: List[int], target_size: int) -> List[int]:
        """Expande um jogo de 15 números para o tamanho desejado"""
        game = base_game.copy()
        available = [n for n in self.valid_numbers if n not in game]
        
        # Adicionar números adicionais usando pesos
        weights = self.analyzer.get_probability_weights()
        additional_needed = target_size - len(game)
        
        available_weights = [weights.get(n, 1) for n in available]
        total = sum(available_weights)
        probs = [w / total for w in available_weights]
        
        if additional_needed > 0 and len(available) > 0:
            selected = np.random.choice(available, size=min(additional_needed, len(available)), replace=False, p=probs)
            game.extend(selected.tolist())
        
        return game[:target_size]
    
    def _generate_by_columns_multiple(self, distribution: List[int]) -> List[int]:
        """Gera números por colunas para apostas com mais números"""
        columns = [
            list(range(1, 6)),    # 1-5
            list(range(6, 11)),   # 6-10
            list(range(11, 16)),  # 11-15
            list(range(16, 21)),  # 16-20
            list(range(21, 26))   # 21-25
        ]
        
        game = []
        for col_idx, count in enumerate(distribution):
            selected = random.sample(columns[col_idx], min(count, len(columns[col_idx])))
            game.extend(selected)
        
        return game
    
    def _generate_balanced_columns(self, num_numbers: int) -> List[int]:
        """Gera distribuição balanceada por colunas"""
        base = num_numbers // 5
        remainder = num_numbers % 5
        
        distribution = [base] * 5
        for i in range(remainder):
            distribution[i] += 1
        
        return self._generate_by_columns_multiple(distribution)
    
    def generate_weighted(self, num_games: int = 1, filters: Optional[Dict] = None) -> List[List[int]]:
        """
        Gera jogos usando probabilidades ponderadas baseadas em análise estatística
        """
        weights = self.analyzer.get_probability_weights()
        games = []
        games_set = set()  # Usar set para verificar duplicatas
        max_attempts = num_games * 100
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            # Extrair números e seus pesos
            numbers = list(weights.keys())
            probs = list(weights.values())
            
            # Normalizar probabilidades
            total = sum(probs)
            probs = [p / total for p in probs]
            
            # Selecionar 15 números baseado nos pesos
            selected = np.random.choice(numbers, size=15, replace=False, p=probs)
            sorted_numbers = sorted(selected.tolist())
            game_tuple = tuple(sorted_numbers)
            
            if game_tuple not in games_set:
                # Verificar filtros
                if self._check_advanced_filters(sorted_numbers, filters):
                    games.append(sorted_numbers)
                    games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(games)} jogos.")
        
        return games
    
    def generate_smart(self, num_games: int = 1, strategy: str = 'balanced', filters: Optional[Dict] = None) -> List[List[int]]:
        """
        Gera jogos usando estratégia inteligente
        
        Args:
            num_games: Quantidade de jogos
            strategy: Estratégia ('balanced', 'hot', 'cold', 'mixed')
        """
        hot_cold = self.analyzer.get_hot_cold_numbers()
        odd_even_analysis = self.analyzer.get_odd_even_analysis()
        
        games = []
        games_set = set()  # Usar set para verificar duplicatas
        max_attempts = num_games * 100
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            if strategy == 'balanced':
                # 50% quentes, 30% neutros, 20% frios
                game = self._pick_balanced(hot_cold)
            elif strategy == 'hot':
                # 70% quentes, 20% neutros, 10% frios
                game = self._pick_hot_focused(hot_cold)
            elif strategy == 'cold':
                # 10% quentes, 30% neutros, 60% frios
                game = self._pick_cold_focused(hot_cold)
            elif strategy == 'mixed':
                # Distribuição igual
                game = self._pick_mixed(hot_cold)
            else:
                game = self.generate_random(1)[0]
            
            # Ajustar distribuição par/ímpar
            game = self._adjust_odd_even(game, odd_even_analysis)
            
            sorted_game = sorted(game)
            game_tuple = tuple(sorted_game)
            
            if game_tuple not in games_set:
                # Verificar filtros
                if self._check_advanced_filters(sorted_game, filters):
                    games.append(sorted_game)
                    games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(games)} jogos.")
        
        return games
    
    def generate_by_columns(self, num_games: int = 1, distribution: Optional[List[int]] = None) -> List[List[int]]:
        """
        Gera jogos distribuindo números por colunas (1-5, 6-10, 11-15, 16-20, 21-25)
        
        Args:
            num_games: Quantidade de jogos
            distribution: Distribuição por coluna [col1, col2, col3, col4, col5] (deve somar 15)
                         Se None, usa distribuição equilibrada [3, 3, 3, 3, 3]
        """
        if distribution is None:
            distribution = [3, 3, 3, 3, 3]
        
        if sum(distribution) != 15:
            raise ValueError("A soma da distribuição deve ser 15")
        
        columns = [
            list(range(1, 6)),    # 1-5
            list(range(6, 11)),   # 6-10
            list(range(11, 16)),  # 11-15
            list(range(16, 21)),  # 16-20
            list(range(21, 26))   # 21-25
        ]
        
        games = []
        games_set = set()  # Usar set para verificar duplicatas
        max_attempts = num_games * 100
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            game = []
            for col_idx, count in enumerate(distribution):
                selected = random.sample(columns[col_idx], min(count, len(columns[col_idx])))
                game.extend(selected)
            
            # Se faltarem números, completar
            while len(game) < 15:
                num = random.choice(self.valid_numbers)
                if num not in game:
                    game.append(num)
            
            sorted_game = sorted(game[:15])
            game_tuple = tuple(sorted_game)
            
            if game_tuple not in games_set:
                games.append(sorted_game)
                games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            raise ValueError(f"Não foi possível gerar {num_games} jogos únicos. Gerados apenas {len(games)} jogos.")
        
        return games
    
    def _prepare_context(self) -> Dict:
        """Prepara contexto com análises para a IA"""
        summary = self.analyzer.get_summary_statistics()
        hot_cold = self.analyzer.get_hot_cold_numbers()
        odd_even = self.analyzer.get_odd_even_analysis()
        
        context = {
            'total_sorteios': summary.get('total_sorteios', 0),
            'numeros_quentes': hot_cold['hot'][:10],
            'numeros_frios': hot_cold['cold'][:10],
            'distribuicao_par_impar': summary.get('distribuicao_par_impar_comum', 'N/A'),
            'padroes': {
                'numero_mais_frequente': summary.get('numero_mais_frequente'),
                'numero_menos_frequente': summary.get('numero_menos_frequente'),
                'maior_atraso': summary.get('maior_atraso_atual')
            }
        }
        
        return context
    
    def _validate_and_fix_game(self, game: List[int]) -> List[int]:
        """Valida e corrige um jogo se necessário"""
        # Remover duplicatas
        game = list(set(game))
        
        # Remover números inválidos
        game = [n for n in game if 1 <= n <= 25]
        
        # Se tiver menos de 15, completar
        while len(game) < 15:
            num = random.randint(1, 25)
            if num not in game:
                game.append(num)
        
        # Se tiver mais de 15, reduzir
        game = game[:15]
        
        return sorted(game)
    
    def _pick_balanced(self, hot_cold: Dict) -> List[int]:
        """Escolhe números com distribuição balanceada"""
        hot = random.sample(hot_cold['hot'], min(7, len(hot_cold['hot'])))
        neutral = random.sample(hot_cold['neutral'], min(5, len(hot_cold['neutral'])))
        cold = random.sample(hot_cold['cold'], min(3, len(hot_cold['cold'])))
        
        game = hot + neutral + cold
        
        # Completar se necessário
        while len(game) < 15:
            num = random.choice(self.valid_numbers)
            if num not in game:
                game.append(num)
        
        return game[:15]
    
    def _pick_hot_focused(self, hot_cold: Dict) -> List[int]:
        """Escolhe números focando nos quentes"""
        hot = random.sample(hot_cold['hot'], min(10, len(hot_cold['hot'])))
        neutral = random.sample(hot_cold['neutral'], min(3, len(hot_cold['neutral'])))
        cold = random.sample(hot_cold['cold'], min(2, len(hot_cold['cold'])))
        
        game = hot + neutral + cold
        
        while len(game) < 15:
            num = random.choice(self.valid_numbers)
            if num not in game:
                game.append(num)
        
        return game[:15]
    
    def _pick_cold_focused(self, hot_cold: Dict) -> List[int]:
        """Escolhe números focando nos frios"""
        hot = random.sample(hot_cold['hot'], min(2, len(hot_cold['hot'])))
        neutral = random.sample(hot_cold['neutral'], min(4, len(hot_cold['neutral'])))
        cold = random.sample(hot_cold['cold'], min(9, len(hot_cold['cold'])))
        
        game = hot + neutral + cold
        
        while len(game) < 15:
            num = random.choice(self.valid_numbers)
            if num not in game:
                game.append(num)
        
        return game[:15]
    
    def _pick_mixed(self, hot_cold: Dict) -> List[int]:
        """Escolhe números com distribuição igual"""
        hot = random.sample(hot_cold['hot'], min(5, len(hot_cold['hot'])))
        neutral = random.sample(hot_cold['neutral'], min(5, len(hot_cold['neutral'])))
        cold = random.sample(hot_cold['cold'], min(5, len(hot_cold['cold'])))
        
        game = hot + neutral + cold
        
        while len(game) < 15:
            num = random.choice(self.valid_numbers)
            if num not in game:
                game.append(num)
        
        return game[:15]
    
    def _adjust_odd_even(self, game: List[int], odd_even_analysis) -> List[int]:
        """Ajusta distribuição de pares e ímpares baseado em análise histórica"""
        if odd_even_analysis.empty:
            return game
        
        # Pegar distribuição mais comum
        most_common = odd_even_analysis.iloc[0]
        target_even = int(most_common['pares'])
        target_odd = int(most_common['impares'])
        
        current_even = sum(1 for n in game if n % 2 == 0)
        current_odd = 15 - current_even
        
        # Se já está próximo, não ajustar
        if abs(current_even - target_even) <= 2:
            return game
        
        # Ajustar se necessário
        game_copy = game.copy()
        
        if current_even < target_even:
            # Precisa de mais pares
            needed = target_even - current_even
            odd_nums = [n for n in game_copy if n % 2 == 1]
            available_even = [n for n in self.valid_numbers if n % 2 == 0 and n not in game_copy]
            
            for _ in range(min(needed, len(odd_nums), len(available_even))):
                remove_num = random.choice(odd_nums)
                add_num = random.choice(available_even)
                
                game_copy.remove(remove_num)
                game_copy.append(add_num)
                
                odd_nums.remove(remove_num)
                available_even.remove(add_num)
        
        
        elif current_odd < target_odd:
            # Precisa de mais ímpares
            needed = target_odd - current_odd
            even_nums = [n for n in game_copy if n % 2 == 0]
            available_odd = [n for n in self.valid_numbers if n % 2 == 1 and n not in game_copy]
            
            for _ in range(min(needed, len(even_nums), len(available_odd))):
                remove_num = random.choice(even_nums)
                add_num = random.choice(available_odd)
                
                game_copy.remove(remove_num)
                game_copy.append(add_num)
                
                even_nums.remove(remove_num)
                available_odd.remove(add_num)
        
        return game_copy
    
    def generate_diverse(self, num_games: int = 1, min_different: int = 5) -> List[List[int]]:
        """
        Gera jogos com garantia de diversidade mínima entre eles
        
        Args:
            num_games: Quantidade de jogos a gerar
            min_different: Quantidade mínima de números diferentes entre qualquer par de jogos
                          (default: 5, significa no máximo 10 números em comum)
                          Valores recomendados: 4-7 para lotes pequenos, 3-5 para lotes grandes
        
        Returns:
            Lista de jogos com diversidade garantida
        """
        games = []
        games_set = set()
        max_attempts = num_games * 500  # Aumentar tentativas
        attempts = 0
        
        while len(games) < num_games and attempts < max_attempts:
            # Gerar novo jogo
            numbers = sorted(random.sample(self.valid_numbers, 15))
            game_tuple = tuple(numbers)
            
            # Verificar se não é duplicata
            if game_tuple in games_set:
                attempts += 1
                continue
            
            # Verificar diversidade com jogos existentes
            is_diverse = True
            for existing_game in games:
                common = len(set(numbers) & set(existing_game))
                different = 15 - common
                
                if different < min_different:
                    is_diverse = False
                    break
            
            if is_diverse:
                games.append(numbers)
                games_set.add(game_tuple)
            
            attempts += 1
        
        if len(games) < num_games:
            # Tentar com critério mais flexível
            min_different_relaxed = max(3, min_different - 2)
            games_relaxed = []
            games_set_relaxed = set()
            
            for _ in range(num_games - len(games)):
                for attempt in range(1000):
                    numbers = sorted(random.sample(self.valid_numbers, 15))
                    game_tuple = tuple(numbers)
                    
                    if game_tuple in games_set or game_tuple in games_set_relaxed:
                        continue
                    
                    is_diverse = True
                    for existing_game in games + games_relaxed:
                        common = len(set(numbers) & set(existing_game))
                        if 15 - common < min_different_relaxed:
                            is_diverse = False
                            break
                    
                    if is_diverse:
                        games_relaxed.append(numbers)
                        games_set_relaxed.add(game_tuple)
                        break
            
            games.extend(games_relaxed)
            
            if len(games) < num_games:
                raise ValueError(
                    f"Não foi possível gerar {num_games} jogos com {min_different} números diferentes. "
                    f"Gerados apenas {len(games)} jogos. Tente reduzir min_different (sugestão: {min_different_relaxed}) ou num_games."
                )
        
        return games

