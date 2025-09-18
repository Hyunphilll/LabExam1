def check_network(mobile_number):

    if len(mobile_number) != 11 or not mobile_number.isdigit():
        return "Invalid input. Please enter exactly 11 digits."

    if mobile_number[:2] != '09':
        return "Invalid number. The first two digits must be '09'."


    key_digits = mobile_number[2:4]


    networks = {
        "Smart": ['13', '14', '20', '21', '28', '29', '30'],
        "TNT": ['09', '09', '10', '11', '12', '18', '19'],
        "Sun": ['22', '23', '32', '33'],
        "Globe": ['15', '16', '17', '25', '26', '27'],
        "TM": ['03', '04', '05', '06', '07'],
        "Red": ['01', '02', '24'],
        "Dito": ['91', '92', '93', '94', '95', '96', '97', '98']
    }


    for network, keys in networks.items():
        if key_digits in keys:
            return f"The network of the mobile number is {network}"

    return "Network not found for the given key digits."


mobile_number = input("Enter a mobile number: ")
print(check_network(mobile_number))
