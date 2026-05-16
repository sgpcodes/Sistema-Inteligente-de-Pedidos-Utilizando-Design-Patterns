from singleton import OrderManager
from factory import ProductFactory
from observer import CustomerNotifier, KitchenNotifier, DeliveryNotifier
from strategy import NoDiscount, PercentageDiscount, FlatDiscount, CouponDiscount
from order_system_pedidos import Order


def ask_choice(prompt, options):
    """Pergunta ao usuário e retorna uma opção válida."""
    options_text = "/".join(options)
    while True:
        value = input(f"{prompt} ({options_text}): ").strip().lower()
        if value in options:
            return value
        print("Opção inválida. Tente novamente.")


def ask_number(prompt, cast=float):
    """Lê um número do usuário e converte para int ou float."""
    while True:
        try:
            return cast(input(prompt).strip().replace(",", ".") or "0")
        except ValueError:
            print("Digite um número válido.")


def create_order(factory):
    """Cria o pedido preenchendo itens até o usuário digitar 'fim'."""
    order = Order()
    order.attach(CustomerNotifier())
    order.attach(KitchenNotifier())
    order.attach(DeliveryNotifier())

    print("\nDigite 'fim' quando terminar o pedido.")
    while True:
        item = input("Produto (pizza/burger/beverage/fim): ").strip().lower()
        if item == "fim":
            if order.items:
                break
            print("O pedido precisa ter pelo menos um item.")
            continue

        if item == "pizza":
            size = ask_choice("Tamanho", {"p", "m", "g"}).upper()
            order.add_item(factory.create_product("pizza", size=size))
        elif item == "burger":
            cheese = ask_choice("Com queijo?", {"s", "n"}) == "s"
            order.add_item(factory.create_product("burger", with_cheese=cheese))
        elif item == "beverage":
            name = input("Nome da bebida: ").strip() or "Refrigerante"
            order.add_item(factory.create_product("beverage", type_name=name))
        else:
            print("Opção inválida.")

    return order


def choose_pricing_strategy(order):
    """Permite escolher e aplicar uma estratégia de desconto ao pedido."""
    print("\n1 sem desconto  2 percentual  3 valor fixo  4 cupom")
    option = ask_choice("Escolha", {"1", "2", "3", "4"})
    if option == "1":
        order.set_pricing_strategy(NoDiscount())
    elif option == "2":
        percent = ask_number("Percentual (%): ", int)
        order.set_pricing_strategy(PercentageDiscount(percent))
    elif option == "3":
        amount = ask_number("Valor desconto: R$ ")
        order.set_pricing_strategy(FlatDiscount(amount))
    else:
        percent = ask_number("Percentual do cupom (%): ", int)
        min_order = ask_number("Valor mínimo para cupom: R$ ")
        order.set_pricing_strategy(CouponDiscount(percent, min_order))


def simulate_order_status(order, pause=True):
    """Muda o status do pedido passo a passo, notificando os observadores."""
    for status in ["Novo", "Em Preparo", "Pronto", "Entregue"]:
        if pause:
            input(f"Pressione Enter para '{status}'...")
        else:
            print(f"Status: {status}")
        order.update_status(status)


def demo_order(order_manager, factory):
    """Executa uma demonstração automática usando os 4 padrões."""
    print("\nDEMONSTRAÇÃO DOS 4 PADRÕES DE PROJETO:")
    print("- Singleton: OrderManager gerencia pedidos em um único lugar.")
    print("- Factory: ProductFactory cria pizza, burger e beverage.")
    print("- Observer: notificadores recebem atualizações de status.")
    print("- Strategy: desconto é aplicado com uma estratégia específica.\n")

    order = Order()
    order.attach(CustomerNotifier())
    order.attach(KitchenNotifier())
    order.attach(DeliveryNotifier())

    order.add_item(factory.create_product("pizza", size="G"))
    order.add_item(factory.create_product("burger", with_cheese=True))
    order.add_item(factory.create_product("beverage", type_name="Coca-Cola"))

    order.set_pricing_strategy(PercentageDiscount(10))
    order_id = order_manager.add_order(order)

    print(f"Pedido de demonstração criado: #{order_id}")
    order.display_order()
    simulate_order_status(order, pause=False)
    print()


def main():
    order_manager = OrderManager()
    factory = ProductFactory()

    demo_order(order_manager, factory)

    if ask_choice("Deseja criar seu próprio pedido?", {"s", "n"}) == "s":
        while True:
            order = create_order(factory)
            order_id = order_manager.add_order(order)
            print(f"\nPedido #{order_id} criado")

            choose_pricing_strategy(order)
            order.display_order()
            simulate_order_status(order)

            if ask_choice("Outro pedido?", {"s", "n"}) == "n":
                break

    print("\nResumo dos pedidos:")
    for saved in order_manager.list_all_orders():
        _, total = saved.calculate_total()
        print(f"Pedido #{saved.id}: {len(saved.items)} itens | R${total:.2f}")


if __name__ == "__main__":
    main()
