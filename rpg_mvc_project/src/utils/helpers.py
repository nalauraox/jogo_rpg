def generate_random_number(min_value, max_value):
    return random.randint(min_value, max_value)

def validate_input(user_input, valid_options):
    return user_input in valid_options

def display_message(message):
    print(message)