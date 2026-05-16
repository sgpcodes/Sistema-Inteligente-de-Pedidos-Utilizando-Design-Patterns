# PADRÃO FACTORY
# Cria diferentes tipos de produtos sem o cliente precisar saber os detalhes

from abc import ABC, abstractmethod # Para criar interfaces abstratas para produtos e estratégias de preço

class Product(ABC):
    """Classe abstrata para produtos.
    Todos os produtos do restaurante seguem esta interface.
    """
    
    @abstractmethod
    def get_price(self):
        # Retorna o preço do produto.
        pass
    
    @abstractmethod
    def get_name(self):
        # Retorna o nome do produto para mostrar no pedido.
        pass


class Pizza(Product):
    def __init__(self, size="M"):
        # Cria uma pizza com tamanho padrão Médio se não for informado.
        self.size = size
    
    def get_price(self):
        # Preço depende do tamanho da pizza.
        prices = {"P": 30.00, "M": 45.00, "G": 60.00}
        return prices.get(self.size, 45.00)
    
    def get_name(self):
        # Nome visível no pedido.
        return f"Pizza {self.size}"


class Burger(Product):
    def __init__(self, with_cheese=False):
        # Cria um hambúrguer com ou sem queijo.
        self.with_cheese = with_cheese
    
    def get_price(self):
        # Tem um valor extra se o hambúrguer tiver queijo.
        return 25.00 + (5.00 if self.with_cheese else 0)
    
    def get_name(self):
        # Retorna o nome do hambúrguer, incluindo se tem queijo.
        cheese_text = " com Queijo" if self.with_cheese else ""
        return f"Hambúrguer{cheese_text}"


class Beverage(Product):
    def __init__(self, type_name="Refrigerante"):
        # Cria uma bebida com nome personalizado.
        self.type_name = type_name
    
    def get_price(self):
        # Bebidas têm preço fixo neste exemplo.
        return 8.00
    
    def get_name(self):
        # Retorna o nome da bebida que será exibido no pedido.
        return self.type_name


class ProductFactory:
    """Factory que cria diferentes tipos de produtos."""
    # O padrão Factory separa a criação dos objetos da parte que usa estes objetos.
    # Assim, o pedido não precisa saber como a pizza ou hambúrguer é construído.
    
    @staticmethod
    def create_product(product_type, **kwargs):
        """
        Cria um produto baseado no tipo.
        
        Args:
            product_type: "pizza", "burger", "beverage"
            **kwargs: parâmetros específicos de cada tipo
        """
        if product_type.lower() == "pizza":
            # Cria uma pizza e retorna o objeto.
            return Pizza(size=kwargs.get("size", "M"))
        
        elif product_type.lower() == "burger":
            # Cria um hambúrguer com ou sem queijo.
            return Burger(with_cheese=kwargs.get("with_cheese", False))
        
        elif product_type.lower() == "beverage":
            # Cria uma bebida com nome personalizado.
            return Beverage(type_name=kwargs.get("type_name", "Refrigerante"))
        
        else:
            # Se o tipo não for reconhecido, o método levanta um erro.
            raise ValueError(f"Tipo de produto inválido: {product_type}")
