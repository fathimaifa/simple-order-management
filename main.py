from order import Order
from order_processor import OrderProcessor

def main():
    order1 = Order('1', 'azhar', '25 okt', 500)
    order2 = Order('2', 'bian', '26 okt', 300)
    order3 = Order('3', "Tsaltsa", '27 okt', 1200)

    processor = OrderProcessor()
    processor.add_order(order1)
    processor.add_order(order2)
    processor.add_order(order3)

    processor.display_orders()

    tax_rate = 0.1
    total_revenue = processor.calculate_total_revenue()
    total_tax = processor.calculate_total_tax(tax_rate)

    print('=== RINGKASAN ===')
    print(f'Total Pendapatan    : {total_revenue}')
    print(f'Total Pajak ({tax_rate*100:.0f}%): {total_tax}')

if __name__ == "__main__":
    main()

    
