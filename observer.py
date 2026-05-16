# PADRÃO OBSERVER
# Notifica múltiplos observadores quando o status do pedido muda

from abc import ABC, abstractmethod


class Observer(ABC):
    """Interface para observadores.
    Um observador recebe notificações quando o pedido muda.
    """
    
    @abstractmethod
    def update(self, order_id, status):
        # Método chamado quando o pedido muda de status.
        pass


class CustomerNotifier(Observer):
    """Notifica o cliente sobre mudanças no pedido"""
    
    def update(self, order_id, status):
        # Envia a notificação para o cliente sempre que o pedido muda de status.
        print(f"📱 Cliente Notificado: Pedido #{order_id} - Status: {status}")


class KitchenNotifier(Observer):
    """Notifica a cozinha sobre novos pedidos"""
    
    def update(self, order_id, status):
        # A cozinha só precisa saber quando o pedido é novo ou pronto.
        if status == "Novo":
            print(f"👨‍🍳 Cozinha Notificada: Novo pedido #{order_id} chegou!")
        elif status == "Pronto":
            print(f"✅ Cozinha Notificada: Pedido #{order_id} está pronto para entrega!")


class DeliveryNotifier(Observer):
    """Notifica sobre status para entrega"""
    
    def update(self, order_id, status):
        # O entregador só é avisado quando o pedido fica pronto ou entregue.
        if status == "Pronto":
            print(f"🚚 Entregador Notificado: Pedido #{order_id} pronto para entrega!")
        elif status == "Entregue":
            print(f"🏁 Sistema: Pedido #{order_id} foi entregue com sucesso!")


class Subject:
    """Gerenciador de observadores.
    O padrão Observer permite que um objeto avise outros objetos quando algo muda.
    """
    
    def __init__(self):
        # Inicializa a lista vazia de observadores.
        self.observers = []
    
    def attach(self, observer):
        """Adiciona um observador.
        Um observador é uma parte do sistema que quer ser avisada quando o pedido muda.
        """
        self.observers.append(observer)
    
    def detach(self, observer):
        """Remove um observador."""
        self.observers.remove(observer)
    
    def notify(self, order_id, status):
        """Notifica todos os observadores."""
        for observer in self.observers:
            observer.update(order_id, status)
