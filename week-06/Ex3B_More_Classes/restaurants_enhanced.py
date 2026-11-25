class Restaurant:
    '''Stores information about a restaurant and displays the details accordingly.'''

    def __init__(self, rest_name, food_type):
        self.rest_name = rest_name
        self.food_type = food_type
        self.number_served = 0
        self.customer_ratings = []

    def describe_rest(self):
        print(f'{self.rest_name} serves {self.food_type}.')

    def rest_open(self):
        print(f'{self.rest_name} is open.')

    def add_num_served(self):
        served_today = int(input('How many customers served today? '))
        self.number_served = self.number_served + served_today

    def print_num_served(self):
        print(f'{self.rest_name} has served {self.number_served} customers')

    def customer_rating(self):
        while True:
            rating = input('How would you rate your experience today on a scale of 1-5 (5 being excellent)? ')
            if rating.isdigit():
                rating = int(rating)
                if 1 <= rating <= 5:
                    break
            print('Please enter a whole number from 1 to 5.')

        self.customer_ratings.append(rating)
        average = sum(self.customer_ratings) / len(self.customer_ratings)
        print(f'Your rating was {rating}. The average rating for this restaurant is {average:.1f}')


restaurant_1 = Restaurant('Taco Bell', 'Mexican food')
restaurant_2 = Restaurant('Subway', 'sandwiches')
restaurant_3 = Restaurant('McDonalds', 'burgers')

restaurant_1.print_num_served()
restaurant_1.add_num_served()
restaurant_1.add_num_served()
restaurant_1.add_num_served()
restaurant_1.print_num_served()

restaurant_1.customer_rating()
restaurant_1.customer_rating()
restaurant_1.customer_rating()