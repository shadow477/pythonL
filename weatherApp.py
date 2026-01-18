import requests
api_key = "5c86f2c3b3a956febbb9a9a06a7f3a71"

def weather():
    while True:
        user_Input = input("Enter a city(Q to quit): ")
        weather_data = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={user_Input}&units=metric&APPID={api_key}")

        if user_Input == "q" :
            break
        if weather_data.json()['cod'] == '404':
            print("No city found")
        else:
            weather = weather_data.json()['weather'][0]['main']
            temp = weather_data.json()['main']['temp']
            False
            print(f"The weather in {user_Input} is: {weather}")
            print(f"The temperature in {user_Input} is: {temp}")
            burger = input("ANOTHER COUNTRY Y/N: ").upper()
            if burger =="Y":
                True
            else: 
                break