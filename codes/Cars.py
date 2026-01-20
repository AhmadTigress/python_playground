def car_info(company, model_name, **details):
    """To prints out all the features of a car"""
    car = { }
    car['manufacturer'] = company
    car['model'] = model_name
    
    #Receive as much info about the car
    for i,j in details.items():
        car[i] = j
    return car
    
details = car_info('sabaru', 'outback', color='blue', tow_package='True')
print(details)