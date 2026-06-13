"""
Utilitários e validadores
"""
from typing import List, Tuple


def validate_numbers(numbers: List[int]) -> Tuple[bool, str]:
    """
    Valida uma lista de números da Lotofácil
    
    Args:
        numbers: Lista de números
        
    Returns:
        Tuple com (válido, mensagem)
    """
    # Verificar quantidade
    if len(numbers) != 15:
        return False, f"Quantidade inválida: {len(numbers)}. Esperado: 15"
    
    # Verificar intervalo
    for num in numbers:
        if not isinstance(num, int):
            return False, f"Número inválido: {num}. Deve ser inteiro"
        
        if num < 1 or num > 25:
            return False, f"Número fora do intervalo: {num}. Válido: 1-25"
    
    # Verificar duplicatas
    if len(set(numbers)) != len(numbers):
        return False, "Existem números duplicados"
    
    return True, "Números válidos"


def format_game_display(numbers: List[int]) -> str:
    """
    Formata números para exibição
    
    Args:
        numbers: Lista de números
        
    Returns:
        String formatada
    """
    sorted_numbers = sorted(numbers)
    return " - ".join([f"{n:02d}" for n in sorted_numbers])


def calculate_prize_simulation(game: List[int], drawn: List[int]) -> dict:
    """
    Simula quantos acertos teriam sido feitos
    
    Args:
        game: Jogo apostado
        drawn: Números sorteados
        
    Returns:
        Dicionário com resultado
    """
    hits = len(set(game) & set(drawn))
    
    prizes = {
        15: "🏆 15 acertos - PRÊMIO PRINCIPAL!",
        14: "🥈 14 acertos - Prêmio secundário",
        13: "🥉 13 acertos - Prêmio terciário",
        12: "✨ 12 acertos",
        11: "✨ 11 acertos"
    }
    
    return {
        'hits': hits,
        'message': prizes.get(hits, f"❌ {hits} acertos - Não premiado"),
        'is_winner': hits >= 11
    }


def get_statistics_summary(numbers: List[int]) -> dict:
    """
    Retorna estatísticas de um jogo
    
    Args:
        numbers: Lista de números
        
    Returns:
        Dicionário com estatísticas
    """
    sorted_numbers = sorted(numbers)
    
    # Par/Ímpar
    even_count = sum(1 for n in numbers if n % 2 == 0)
    odd_count = 15 - even_count
    
    # Sequências
    consecutive = 0
    max_consecutive = 0
    for i in range(1, len(sorted_numbers)):
        if sorted_numbers[i] == sorted_numbers[i-1] + 1:
            consecutive += 1
            max_consecutive = max(max_consecutive, consecutive + 1)
        else:
            consecutive = 0
    
    # Distribuição por colunas
    columns = {
        '1-5': sum(1 for n in numbers if 1 <= n <= 5),
        '6-10': sum(1 for n in numbers if 6 <= n <= 10),
        '11-15': sum(1 for n in numbers if 11 <= n <= 15),
        '16-20': sum(1 for n in numbers if 16 <= n <= 20),
        '21-25': sum(1 for n in numbers if 21 <= n <= 25)
    }
    
    # Soma total
    total_sum = sum(numbers)
    
    return {
        'pares': even_count,
        'impares': odd_count,
        'maior_sequencia': max_consecutive,
        'distribuicao_colunas': columns,
        'soma_total': total_sum,
        'media': total_sum / 15,
        'menor_numero': min(numbers),
        'maior_numero': max(numbers)
    }


def compare_games(game1: List[int], game2: List[int]) -> dict:
    """
    Compara dois jogos
    
    Args:
        game1: Primeiro jogo
        game2: Segundo jogo
        
    Returns:
        Dicionário com comparação
    """
    common = set(game1) & set(game2)
    only_game1 = set(game1) - set(game2)
    only_game2 = set(game2) - set(game1)
    
    return {
        'numeros_comuns': sorted(list(common)),
        'quantidade_comum': len(common),
        'apenas_jogo1': sorted(list(only_game1)),
        'apenas_jogo2': sorted(list(only_game2)),
        'similaridade': (len(common) / 15) * 100
    }


def generate_text_report(games: List[List[int]], include_stats: bool = True) -> str:
    """
    Gera relatório em texto dos jogos
    
    Args:
        games: Lista de jogos
        include_stats: Se deve incluir estatísticas
        
    Returns:
        String com relatório
    """
    report = "="*60 + "\n"
    report += "LOTOFÁCIL AI - RELATÓRIO DE JOGOS GERADOS\n"
    report += "="*60 + "\n\n"
    
    for idx, game in enumerate(games, 1):
        report += f"JOGO {idx:02d}: {format_game_display(game)}\n"
        
        if include_stats:
            stats = get_statistics_summary(game)
            report += f"  Pares/Ímpares: {stats['pares']}/{stats['impares']}\n"
            report += f"  Maior sequência: {stats['maior_sequencia']}\n"
            report += f"  Soma: {stats['soma_total']} (média: {stats['media']:.1f})\n"
            report += f"  Distribuição: "
            report += " | ".join([f"{k}:{v}" for k, v in stats['distribuicao_colunas'].items()])
            report += "\n"
        
        report += "\n"
    
    report += "="*60 + "\n"
    report += f"Total de jogos gerados: {len(games)}\n"
    report += "="*60 + "\n"
    
    return report
