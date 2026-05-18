print("=====================\nsalendra rakha wijaya\n241080200064\n=====================")
products = ['fanta', 'kopi', 'sprite', 'pepsi', 'air mineral']
print('products list:', products)

prices = (5000, 6000, 7000, 8000, 9000)
print('prices tuple:', prices)

categories = {'beverages', 'snacks'}
print('categories set:', categories)

stocks = {
    'fanta': 100,
    'kopi': 200,
    'sprite': 300,
    'pepsi': 400,
    'air mineral': 500
}
print('stocks dictionary:', stocks)

#untuk mengecek apakah barang ada di dalam daftar dan harganya
def get_product():
    print('barang yang tersedia')
    for i, product in enumerate(products):
        print(f'{i + 1}. {product} - ${prices[i]}')
        
#untuk fungsi membeli barang
def buy_product(product_name, quantity):
    if product_name in stocks and stocks[product_name] >= quantity:
        total_cons = prices[products.index(product_name)] * quantity
        stocks[product_name] -= quantity
        print(f'Anda telah membeli {product_name} {quantity}(s) dengan total harga ${total_cons:.2f}.')
    else:
        print(f'Barang {product_name} tidak tersedia atau stok tidak mencukupi.')

#fungsi untuk menampilkan stock
def show_stock():
    print('stock saat ini')
    for product, quantity in stocks.items():
        print(f'{product}: {quantity}') 

get_product()

buy_product('fanta', 10)
buy_product('coke', 5)

show_stock()