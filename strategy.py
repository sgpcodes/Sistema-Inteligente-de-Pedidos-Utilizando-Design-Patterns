# PADRÃO STRATEGY
# Define diferentes estratégias de cálculo de preço em runtime

from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    """Interface abstrata para estratégias de preço.
    O padrão Strategy permite trocar o cálculo sem mudar a classe do pedido.
    """
    
    @abstractmethod
    def calculate(self, original_price):
        # Retorna o preço final a partir do preço original.
        pass
    
    @abstractmethod
    def get_description(self):
        # Retorna uma descrição da estratégia usada.
        pass


class NoDiscount(PricingStrategy):
    """Sem desconto - preço normal"""
    
    def calculate(self, original_price):
        # Retorna o valor original sem desconto.
        return original_price
    
    def get_description(self):
        # Informa que essa estratégia não aplica desconto.
        return "Sem Desconto"


class PercentageDiscount(PricingStrategy):
    """Desconto em percentual"""
    
    def __init__(self, percentage):
        # Armazena a porcentagem de desconto.
        self.percentage = percentage
    
    def calculate(self, original_price):
        # Calcula o desconto percentual e devolve o valor final.
        discount = original_price * (self.percentage / 100)
        return original_price - discount
    
    def get_description(self):
        return f"Desconto de {self.percentage}%"


class FlatDiscount(PricingStrategy):
    """Desconto fixo em reais"""
    
    def __init__(self, amount):
        # Armazena o valor fixo de desconto.
        self.amount = amount
    
    def calculate(self, original_price):
        # Subtrai um valor fixo do preço total.
        final_price = original_price - self.amount
        return max(final_price, 0)  # Não pode ser negativo
    
    def get_description(self):
        return f"Desconto de R${self.amount:.2f}"


class CouponDiscount(PricingStrategy):
    """Desconto com cupom (percentual para pedidos acima de valor mínimo)"""
    
    def __init__(self, percentage, min_order):
        # Armazena a porcentagem do cupom e o valor mínimo do pedido.
        self.percentage = percentage
        self.min_order = min_order
    
    def calculate(self, original_price):
        # Aplica o desconto apenas se o pedido atingir o valor mínimo.
        if original_price >= self.min_order:
            discount = original_price * (self.percentage / 100)
            return original_price - discount
        return original_price
    
    def get_description(self):
        return f"Cupom: {self.percentage}% de desconto (mín. R${self.min_order:.2f})"
