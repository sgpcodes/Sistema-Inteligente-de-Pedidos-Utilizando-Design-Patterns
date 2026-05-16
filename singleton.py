# PADRÃO SINGLETON
# Garante que apenas UMA instância do OrderManager exista na aplicação.
# Isso significa que todos os pedidos são administrados pelo mesmo objeto.

class OrderManager:
    """
    Singleton que gerencia todos os pedidos do sistema.
    Garante que há apenas uma instância dele em toda a aplicação.
    """
    # Variável de classe que guarda a única instância disponível.
    _instance = None
    
    def __new__(cls):
        # O método __new__ controla a criação do objeto.
        # Se não existe instância, criamos e inicializamos os dados.
        if cls._instance is None:
            cls._instance = super(OrderManager, cls).__new__(cls)
            cls._instance.orders = {}
            cls._instance.order_counter = 0
        # Retorna sempre a mesma instância.
        return cls._instance
    
    def add_order(self, order):
        # Adiciona um pedido ao gerenciador.
        # Atualiza o contador de pedidos e define o ID único do pedido.
        self.order_counter += 1
        order.id = self.order_counter
        self.orders[order.id] = order
        return order.id
    
    def get_order(self, order_id):
        # Retorna o pedido com o ID informado, ou None se não existir.
        return self.orders.get(order_id)
    
    def list_all_orders(self):
        # Retorna todos os pedidos cadastrados no gerenciador.
        return list(self.orders.values())
