# SISTEMA DE PEDIDOS - INTEGRANDO TODOS OS PADRÕES
# Este módulo é o coração do sistema de pedidos, onde integramos os padrões Singleton, Factory, Observer e Strategy.

from singleton import OrderManager
from factory import ProductFactory
from observer import Subject, CustomerNotifier, KitchenNotifier, DeliveryNotifier
from strategy import NoDiscount, PercentageDiscount, FlatDiscount, CouponDiscount


class Order(Subject):
    """Representa um pedido com todos os padrões integrados."""
    # O pedido herda de Subject para usar o padrão Observer.
    # Ele também usa Strategy para calcular o preço de formas diferentes.
    
    def __init__(self):
        # Inicializa o pedido com lista vazia de itens e status inicial.
        super().__init__()
        self.id = None
        self.items = []
        self.status = "Novo"
        self.pricing_strategy = NoDiscount()  # Strategy padrão
    
    def add_item(self, product):
        """Adiciona um produto ao pedido."""
        # Cada produto pode ser Pizza, Burger ou Beverage.
        self.items.append(product)
    
    def set_pricing_strategy(self, strategy):
        """Define a estratégia de preço (Strategy Pattern)."""
        # Troca o modo de calcular o preço do pedido.
        self.pricing_strategy = strategy
    
    def calculate_total(self):
        """Calcula o total com a estratégia de preço definida."""
        # Primeiro somamos o preço dos itens do pedido.
        subtotal = sum(item.get_price() for item in self.items)
        # Depois aplicamos a estratégia de preço escolhida.
        final_price = self.pricing_strategy.calculate(subtotal)
        return subtotal, final_price
    
    def update_status(self, new_status):
        """Muda o status e notifica todos os observadores."""
        # Atualiza o status local do pedido e dispara eventos.
        self.status = new_status
        self.notify(self.id, new_status)
    
    def display_order(self):
        """Exibe os detalhes do pedido."""
        subtotal, final_price = self.calculate_total()
        print(f"\n{'='*60}")
        print(f"PEDIDO #{self.id}")
        print(f"Status: {self.status}")
        print(f"{'-'*60}")
        print("ITENS:")
        for i, item in enumerate(self.items, 1):
            print(f"  {i}. {item.get_name():<30} R${item.get_price():>8.2f}")
        print(f"{'-'*60}")
        print(f"Subtotal:              R${subtotal:>8.2f}")
        print(f"Estratégia de Preço:   {self.pricing_strategy.get_description()}")
        print(f"Total:                 R${final_price:>8.2f}")
        print(f"{'='*60}\n")
        # Exibe o pedido completo com itens, subtotal e total final.



