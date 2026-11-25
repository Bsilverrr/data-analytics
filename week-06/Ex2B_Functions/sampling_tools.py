import random

products = ['Laptop', 'Monitor', 'Keyboard', 'Mouse', 'Webcam',
            'Headset', 'Docking Station', 'USB Hub', 'Desk Lamp', 'Surge Protector']

# a) Product of the Day - one random item
product_of_the_day = random.choice(products)
print(f'Product of the Day: {product_of_the_day}')

# b) Three products for a usability survey, no repeats
survey_products = random.sample(products, 3)
print(f'Usability survey products: {survey_products}')

# c) All products in randomized order
random.shuffle(products)
print(f'Products in randomized order: {products}')

# d) Simulated daily transaction count
daily_transactions = random.randint(50, 300)
print(f'Simulated daily transaction count: {daily_transactions}')