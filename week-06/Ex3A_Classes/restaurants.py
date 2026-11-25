class Restaurant:
    '''Stores information about a restaurant and displays the details accordingly.'''

    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type

    def describe_rest(self):
        print(f'{self.rest_name} serves {self.food_type}.')

    def rest_open(self):
        print(f'{self.rest_name} is open.')


restaurant_1 = Restaurant('Taco Bell', 'Mexican food')
restaurant_2 = Restaurant('Subway', 'sandwiches')
restaurant_3 = Restaurant('McDonalds', 'burgers')

restaurant_1.describe_rest()
restaurant_1.rest_open()
print()

restaurant_2.describe_rest()
restaurant_2.rest_open()
print()

restaurant_3.describe_rest()
restaurant_3.rest_open()