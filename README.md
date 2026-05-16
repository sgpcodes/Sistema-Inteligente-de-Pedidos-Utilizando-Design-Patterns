# README - PADRÕES DE PROJETO IMPLEMENTADOS

## 🎯 Objetivo
Sistema simples de gerenciamento de pedidos de restaurante que demonstra 4 padrões de projeto distintos e integrados.

---

## 📋 Padrões de Projeto Utilizados

### 1️⃣ **SINGLETON** (Padrão Criacional)
**Arquivo**: `singleton.py`
**Problema**: Garantir que exista apenas UMA instância do gerenciador de pedidos em toda aplicação

**Implementação**:
- Classe `OrderManager` garante uma única instância
- Sobrescreve `__new__()` para controlar a instanciação
- Mantém estado compartilhado (pedidos e contador de IDs)

**Onde é usado**:
- `order_manager = OrderManager()` - sempre retorna a mesma instância
- Garante que todos os pedidos são registrados no mesmo lugar

---

### 2️⃣ **FACTORY** (Padrão Criacional)
**Arquivo**: `factory.py`
**Problema**: Criar diferentes tipos de produtos (Pizza, Hambúrguer, Bebida) sem o cliente precisar saber os detalhes

**Implementação**:
- Classe abstrata `Product` define interface comum
- Subclasses: `Pizza`, `Burger`, `Beverage`
- `ProductFactory.create_product()` cria produtos baseado no tipo

**Onde é usado**:
```python
pizza = factory.create_product("pizza", size="G")
burger = factory.create_product("burger", with_cheese=True)
bebida = factory.create_product("beverage", type_name="Coca-Cola")
```

---

### 3️⃣ **OBSERVER** (Padrão Comportamental)
**Arquivo**: `observer.py`
**Problema**: Notificar múltiplas entidades (cliente, cozinha, entregador) quando o status do pedido muda

**Implementação**:
- Classe abstrata `Observer` define interface de observadores
- Observadores concretos: `CustomerNotifier`, `KitchenNotifier`, `DeliveryNotifier`
- Classe `Subject` gerencia a lista de observadores e dispara notificações

**Onde é usado**:
```python
order.attach(CustomerNotifier())
order.attach(KitchenNotifier())
order.update_status("Pronto")  # Notifica todos!
```

---

### 4️⃣ **STRATEGY** (Padrão Comportamental)
**Arquivo**: `strategy.py`
**Problema**: Calcular o preço final do pedido com diferentes estratégias (sem desconto, desconto %, desconto fixo, cupom)

**Implementação**:
- Classe abstrata `PricingStrategy` define interface
- Estratégias concretas:
  - `NoDiscount` - sem desconto
  - `PercentageDiscount` - desconto percentual
  - `FlatDiscount` - desconto fixo
  - `CouponDiscount` - cupom com valor mínimo

**Onde é usado**:
```python
order.set_pricing_strategy(PercentageDiscount(10))
total = order.calculate_total()  # Usa a estratégia selecionada
```

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.6+

### Execução
```bash
python order_system.py
```

### Saída Esperada
- ✓ Demonstração de Singleton (mesma instância)
- ✓ Factory criando 3 produtos diferentes
- ✓ Observer notificando clientes/cozinha/entregador
- ✓ Strategy aplicando 4 diferentes estratégias de preço
- ✓ Mudança de status disparando notificações
- ✓ Segundo pedido com estratégia diferente

---

## 🏗️ Estrutura de Arquivos

```
trab.marcio/
├── singleton.py        # Padrão Singleton
├── factory.py          # Padrão Factory
├── observer.py         # Padrão Observer
├── strategy.py         # Padrão Strategy
├── order_system.py     # Sistema integrado + exemplo
└── README.md           # Este arquivo
```

---

## 📊 Diagrama de Integração

```
Order (Subject + Strategy)
├── ├── Observadores (Observer Pattern)
│   ├── CustomerNotifier
│   ├── KitchenNotifier
│   └── DeliveryNotifier
│
├── ├── Estratégias de Preço (Strategy Pattern)
│   ├── NoDiscount
│   ├── PercentageDiscount
│   ├── FlatDiscount
│   └── CouponDiscount
│
├── ├── Produtos (Factory Pattern)
│   ├── Pizza
│   ├── Burger
│   └── Beverage
│
└── └── OrderManager (Singleton Pattern)
    └── Gerencia todas as instâncias de Order
```

---

## 💡 Por que esses padrões?

| Padrão | Benefício |
|--------|-----------|
| **Singleton** | Uma única fonte de verdade para os pedidos |
| **Factory** | Flexibilidade para adicionar novos tipos de produtos |
| **Observer** | Desacoplamento entre pedidos e notificadores |
| **Strategy** | Alterar estratégia de preço em runtime sem modificar código |

---

## ✅ Validação dos Padrões

- ✓ **Singleton**: `OrderManager` é instanciada uma única vez
- ✓ **Factory**: Novos produtos podem ser criados sem editar Order
- ✓ **Observer**: Múltiplos observadores recebem notificações
- ✓ **Strategy**: Preço muda dinamicamente com diferentes estratégias

---

## 🔧 Extensibilidade

Exemplo: Adicionar novo produto
```python
# Basta adicionar em factory.py
class Salad(Product):
    def get_price(self):
        return 20.00
    def get_name(self):
        return "Salada"

# E usar:
salad = factory.create_product("salad")
```

Exemplo: Adicionar novo observador
```python
# Basta criar novo observador
class AdminNotifier(Observer):
    def update(self, order_id, status):
        print(f"Admin alerta: Pedido #{order_id} - {status}")

# E anexar ao pedido
order.attach(AdminNotifier())
```

---

**Autor**: Trabalho acadêmico sobre Design Patterns  
**Data**: 2026  
**Linguagem**: Python 3
