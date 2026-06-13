"""
Módulo de integração com provedores de IA (OpenAI, Gemini, Groq)
"""
import os
import json
from typing import List, Dict, Optional
from abc import ABC, abstractmethod
import random


class AIProvider(ABC):
    """Classe base para provedores de IA"""
    
    @abstractmethod
    def generate_numbers(self, context: Dict, num_games: int = 1, temperature: float = 0.8) -> List[List[int]]:
        """Gera números usando IA"""
        pass
    
    @abstractmethod
    def is_configured(self) -> bool:
        """Verifica se o provedor está configurado"""
        pass


class OpenAIProvider(AIProvider):
    """Provedor OpenAI (GPT-4)"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.client = None
        
        if self.api_key:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
            except ImportError:
                print("⚠️ Biblioteca OpenAI não instalada. Execute: pip install openai")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar OpenAI: {e}")
    
    def is_configured(self) -> bool:
        return self.client is not None
    
    def generate_numbers(self, context: Dict, num_games: int = 1, temperature: float = 0.8) -> List[List[int]]:
        """Gera números usando GPT-4"""
        if not self.is_configured():
            raise ValueError("OpenAI não está configurado. Verifique sua API key.")
        
        prompt = self._build_prompt(context, num_games)
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {
                        "role": "system",
                        "content": "Você é um especialista em análise matemática e estatística de loteria. Sua tarefa é gerar números para a Lotofácil baseado em padrões históricos e probabilidades."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=1000
            )
            
            result_text = response.choices[0].message.content
            games = self._parse_response(result_text, num_games)
            
            return games
            
        except Exception as e:
            print(f"Erro ao gerar números com OpenAI: {e}")
            return self._generate_fallback(context, num_games)
    
    def _build_prompt(self, context: Dict, num_games: int) -> str:
        """Constrói o prompt para a IA"""
        prompt = f"""Gere {num_games} jogo(s) da Lotofácil (15 números de 1 a 25) baseado nas seguintes análises:

ESTATÍSTICAS DOS DADOS HISTÓRICOS:
- Total de sorteios analisados: {context.get('total_sorteios', 0)}
- Números mais frequentes: {context.get('numeros_quentes', [])}
- Números menos frequentes: {context.get('numeros_frios', [])}
- Distribuição comum par/ímpar: {context.get('distribuicao_par_impar', 'N/A')}

PADRÕES IDENTIFICADOS:
{json.dumps(context.get('padroes', {}), indent=2, ensure_ascii=False)}

INSTRUÇÕES:
1. Cada jogo deve ter EXATAMENTE 15 números únicos
2. Números devem estar entre 1 e 25
3. Balance números quentes, frios e neutros
4. Considere a distribuição par/ímpar histórica
5. Evite padrões óbvios (sequências longas, todos pares, etc.)

FORMATO DE RESPOSTA:
Retorne APENAS os números em formato JSON, um jogo por linha:
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
[2, 3, 5, 7, 9, 11, 13, 15, 17, 19, 20, 22, 23, 24, 25]
"""
        return prompt
    
    def _parse_response(self, response_text: str, num_games: int) -> List[List[int]]:
        """Extrai números da resposta da IA"""
        games = []
        
        # Tentar extrair arrays JSON
        lines = response_text.strip().split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith('[') and line.endswith(']'):
                try:
                    numbers = json.loads(line)
                    if len(numbers) == 15 and all(1 <= n <= 25 for n in numbers):
                        games.append(sorted(list(set(numbers))))
                except:
                    continue
        
        # Se não conseguiu extrair suficientes, completar
        while len(games) < num_games:
            games.append(self._generate_smart_random())
        
        return games[:num_games]
    
    def _generate_smart_random(self) -> List[int]:
        """Gera um jogo aleatório inteligente"""
        numbers = random.sample(range(1, 26), 15)
        return sorted(numbers)
    
    def _generate_fallback(self, context: Dict, num_games: int) -> List[List[int]]:
        """Gera números de fallback em caso de erro"""
        return [self._generate_smart_random() for _ in range(num_games)]


class GeminiProvider(AIProvider):
    """Provedor Google Gemini"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        self.model = None
        
        if self.api_key:
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                # Usando gemini-2.5-pro que é mais avançado
                self.model = genai.GenerativeModel('gemini-2.5-pro')
            except ImportError:
                print("⚠️ Biblioteca Google Generative AI não instalada. Execute: pip install google-generativeai")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar Gemini: {e}")
    
    def is_configured(self) -> bool:
        return self.model is not None
    
    def generate_numbers(self, context: Dict, num_games: int = 1, temperature: float = 0.8) -> List[List[int]]:
        """Gera números usando Gemini"""
        if not self.is_configured():
            raise ValueError("Gemini não está configurado. Verifique sua API key.")
        
        prompt = self._build_prompt(context, num_games)
        
        try:
            import google.generativeai as genai
            response = self.model.generate_content(
                prompt,
                generation_config=genai.types.GenerationConfig(temperature=temperature)
            )
            games = self._parse_response(response.text, num_games)
            return games
            
        except Exception as e:
            print(f"Erro ao gerar números com Gemini: {e}")
            return self._generate_fallback(context, num_games)
    
    def _build_prompt(self, context: Dict, num_games: int) -> str:
        """Constrói o prompt para a IA"""
        prompt = f"""Você é um especialista em análise estatística de loteria. Gere {num_games} jogo(s) da Lotofácil.

REGRAS DA LOTOFÁCIL:
- Cada jogo tem EXATAMENTE 15 números
- Números de 1 a 25 (sem repetição)

DADOS HISTÓRICOS:
- Sorteios analisados: {context.get('total_sorteios', 0)}
- Números quentes (mais frequentes): {context.get('numeros_quentes', [])}
- Números frios (menos frequentes): {context.get('numeros_frios', [])}
- Padrão comum: {context.get('distribuicao_par_impar', 'N/A')}

ESTRATÉGIA:
1. Balance números quentes (40%), neutros (40%), frios (20%)
2. Mantenha distribuição equilibrada de pares e ímpares
3. Evite sequências muito longas
4. Distribua pelos 5 grupos (1-5, 6-10, 11-15, 16-20, 21-25)

FORMATO:
Retorne apenas os números em formato JSON array:
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
"""
        return prompt
    
    def _parse_response(self, response_text: str, num_games: int) -> List[List[int]]:
        """Extrai números da resposta da IA"""
        games = []
        lines = response_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if line.startswith('[') and line.endswith(']'):
                try:
                    numbers = json.loads(line)
                    if len(numbers) == 15 and all(1 <= n <= 25 for n in numbers):
                        games.append(sorted(list(set(numbers))))
                except:
                    continue
        
        while len(games) < num_games:
            games.append(self._generate_smart_random())
        
        return games[:num_games]
    
    def _generate_smart_random(self) -> List[int]:
        """Gera um jogo aleatório inteligente"""
        numbers = random.sample(range(1, 26), 15)
        return sorted(numbers)
    
    def _generate_fallback(self, context: Dict, num_games: int) -> List[List[int]]:
        """Gera números de fallback"""
        return [self._generate_smart_random() for _ in range(num_games)]


class GroqProvider(AIProvider):
    """Provedor Groq (Llama)"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('GROQ_API_KEY')
        self.client = None
        
        if self.api_key:
            try:
                from groq import Groq
                self.client = Groq(api_key=self.api_key)
            except ImportError:
                print("⚠️ Biblioteca Groq não instalada. Execute: pip install groq")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar Groq: {e}")
    
    def is_configured(self) -> bool:
        return self.client is not None
    
    def generate_numbers(self, context: Dict, num_games: int = 1, temperature: float = 0.7) -> List[List[int]]:
        """Gera números usando Groq/Llama"""
        if not self.is_configured():
            raise ValueError("Groq não está configurado. Verifique sua API key.")
        
        prompt = self._build_prompt(context, num_games)
        
        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "Você é um especialista em probabilidade e estatística para loteria."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                max_tokens=1000
            )
            
            result_text = response.choices[0].message.content
            games = self._parse_response(result_text, num_games)
            
            return games
            
        except Exception as e:
            print(f"Erro ao gerar números com Groq: {e}")
            return self._generate_fallback(context, num_games)
    
    def _build_prompt(self, context: Dict, num_games: int) -> str:
        """Constrói o prompt para a IA"""
        prompt = f"""Gere {num_games} jogo(s) da Lotofácil com base em análise estatística.

ESPECIFICAÇÕES:
- 15 números por jogo
- Intervalo: 1 a 25
- Sem repetição

ANÁLISE HISTÓRICA ({context.get('total_sorteios', 0)} sorteios):
- Top 5 mais frequentes: {context.get('numeros_quentes', [])[:5]}
- Top 5 menos frequentes: {context.get('numeros_frios', [])[:5]}
- Padrão comum: {context.get('distribuicao_par_impar', 'N/A')}

ESTRATÉGIA DE GERAÇÃO:
1. Use 40% de números quentes
2. Use 40% de números neutros
3. Use 20% de números frios
4. Balance pares e ímpares
5. Distribua entre as 5 faixas (1-5, 6-10, 11-15, 16-20, 21-25)

RESPOSTA:
Retorne apenas arrays JSON, um por linha:
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
"""
        return prompt
    
    def _parse_response(self, response_text: str, num_games: int) -> List[List[int]]:
        """Extrai números da resposta da IA"""
        games = []
        lines = response_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if line.startswith('[') and line.endswith(']'):
                try:
                    numbers = json.loads(line)
                    if len(numbers) == 15 and all(1 <= n <= 25 for n in numbers):
                        games.append(sorted(list(set(numbers))))
                except:
                    continue
        
        while len(games) < num_games:
            games.append(self._generate_smart_random())
        
        return games[:num_games]
    
    def _generate_smart_random(self) -> List[int]:
        """Gera um jogo aleatório inteligente"""
        numbers = random.sample(range(1, 26), 15)
        return sorted(numbers)
    
    def _generate_fallback(self, context: Dict, num_games: int) -> List[List[int]]:
        """Gera números de fallback"""
        return [self._generate_smart_random() for _ in range(num_games)]


class AnthropicProvider(AIProvider):
    """Provedor Anthropic (Claude)"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ANTHROPIC_API_KEY')
        self.client = None
        
        if self.api_key:
            try:
                from anthropic import Anthropic
                self.client = Anthropic(api_key=self.api_key)
            except ImportError:
                print("⚠️ Biblioteca Anthropic não instalada. Execute: pip install anthropic")
            except Exception as e:
                print(f"⚠️ Erro ao inicializar Anthropic: {e}")
    
    def is_configured(self) -> bool:
        return self.client is not None
    
    def generate_numbers(self, context: Dict, num_games: int = 1, temperature: float = 0.8) -> List[List[int]]:
        """Gera números usando Claude"""
        if not self.is_configured():
            raise ValueError("Anthropic não está configurado. Verifique sua API key.")
        
        prompt = self._build_prompt(context, num_games)
        
        try:
            response = self.client.messages.create(
                model="claude-3-5-sonnet-20240620",
                max_tokens=1000,
                temperature=temperature,
                system="Você é um especialista em probabilidade e estatística para loteria. Sua tarefa é gerar números para a Lotofácil baseado em padrões históricos.",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            result_text = response.content[0].text
            games = self._parse_response(result_text, num_games)
            
            return games
            
        except Exception as e:
            print(f"Erro ao gerar números com Anthropic: {e}")
            return self._generate_fallback(context, num_games)
    
    def _build_prompt(self, context: Dict, num_games: int) -> str:
        """Constrói o prompt para a IA"""
        prompt = f"""Gere {num_games} jogo(s) da Lotofácil (15 números de 1 a 25) baseado nestas análises:

DADOS HISTÓRICOS:
- Total de sorteios analisados: {context.get('total_sorteios', 0)}
- Números mais frequentes: {context.get('numeros_quentes', [])}
- Números menos frequentes: {context.get('numeros_frios', [])}
- Distribuição comum par/ímpar: {context.get('distribuicao_par_impar', 'N/A')}

PADRÕES IDENTIFICADOS:
{json.dumps(context.get('padroes', {}), indent=2, ensure_ascii=False)}

INSTRUÇÕES:
1. Cada jogo deve ter EXATAMENTE 15 números únicos
2. Números devem estar entre 1 e 25
3. Balance números quentes, frios e neutros
4. Considere a distribuição par/ímpar histórica

FORMATO DE RESPOSTA OBRIGATÓRIO:
Retorne APENAS os números em formato JSON, um jogo por linha, sem formatação markdown:
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
"""
        return prompt
    
    def _parse_response(self, response_text: str, num_games: int) -> List[List[int]]:
        """Extrai números da resposta da IA"""
        games = []
        lines = response_text.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            if line.startswith('[') and line.endswith(']'):
                try:
                    numbers = json.loads(line)
                    if len(numbers) == 15 and all(1 <= n <= 25 for n in numbers):
                        games.append(sorted(list(set(numbers))))
                except:
                    continue
        
        while len(games) < num_games:
            games.append(self._generate_smart_random())
        
        return games[:num_games]
    
    def _generate_smart_random(self) -> List[int]:
        """Gera um jogo aleatório inteligente"""
        numbers = random.sample(range(1, 26), 15)
        return sorted(numbers)
    
    def _generate_fallback(self, context: Dict, num_games: int) -> List[List[int]]:
        """Gera números de fallback"""
        return [self._generate_smart_random() for _ in range(num_games)]


class AIProviderFactory:
    """Factory para criar provedores de IA"""
    
    @staticmethod
    def create(provider_name: str, api_key: Optional[str] = None) -> AIProvider:
        """
        Cria um provedor de IA
        
        Args:
            provider_name: Nome do provedor ('openai', 'gemini', 'groq', 'anthropic')
            api_key: API key (opcional, pode vir do .env)
        """
        provider_name = provider_name.lower()
        
        if provider_name == 'openai':
            return OpenAIProvider(api_key)
        elif provider_name == 'gemini':
            return GeminiProvider(api_key)
        elif provider_name == 'groq':
            return GroqProvider(api_key)
        elif provider_name == 'anthropic':
            return AnthropicProvider(api_key)
        else:
            raise ValueError(f"Provedor desconhecido: {provider_name}. Use 'openai', 'gemini', 'groq' ou 'anthropic'.")
    
    @staticmethod
    def get_available_providers() -> List[str]:
        """Retorna lista de provedores disponíveis"""
        providers = []
        
        if os.getenv('OPENAI_API_KEY'):
            providers.append('openai')
        if os.getenv('GEMINI_API_KEY'):
            providers.append('gemini')
        if os.getenv('GROQ_API_KEY'):
            providers.append('groq')
        if os.getenv('ANTHROPIC_API_KEY'):
            providers.append('anthropic')
        
        return providers
