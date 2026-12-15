is_raining = False
temp = 45 


if is_raining or temp < 5 or temp > 35 :
    print("Stay indoors.")
else:
    print("You can go outside.")






temp2 =  45
is_sunny = False

if is_sunny and temp2 >= 20 and temp2 <= 30:
    print("You can go outside its warm")
    print("it's sunny")
elif is_sunny and temp2 <= 20:
    print("You can go outside but it's cold")
    print("it's sunny")
elif is_sunny and temp2 >= 30:
    print("You can go outside but it's hot")
    print("it's sunny")
elif not is_sunny and temp2 >= 20 and temp2 <= 30:
    print("You can go outside but it's cloudy")
    print("it's not sunny")
elif not is_sunny and temp2 <= 20:
    print("You can go outside but it's cold and cloudy")
    print("it's not sunny")
else :
    print("You can go outside but it's hot and cloudy")
    print("it's not sunny")        
