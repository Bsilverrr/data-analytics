def display_mailing_label(name, address, city, state, zip_code):
    print(name)
    print(address)
    print(f'{city}, {state} {zip_code}')
    print()


def add_numbers(*numbers):
    total = sum(numbers)
    equation = ' + '.join(str(number) for number in numbers)
    print(f'{equation} = {total}')


def display_receipt(total_due, amount_paid):
    change_due = amount_paid - total_due
    print(f'Total Due: ${total_due:.2f}')
    print(f'Amount Paid: ${amount_paid:.2f}')
    print()
    if amount_paid < total_due:
        print(f'Remaining balance to be paid: ${abs(change_due):.2f}')
    else:
        print(f'Change Due: ${change_due:.2f}')
    print()


# Two mailing labels
display_mailing_label('Brandon Silverio', '42 Mulberry Lane', 'Newark', 'NJ', '07102')
display_mailing_label('Ying Yang', '9 Oak Street', 'Edison', 'NJ', '07041')

# One number, two numbers, several numbers
add_numbers(3)
add_numbers(3, 15)
add_numbers(3, 15, 22, 4, 7)
print()

# Overpay, exact, underpay
display_receipt(45.50, 60.00)
display_receipt(45.50, 45.50)
display_receipt(45.50, 30.00)