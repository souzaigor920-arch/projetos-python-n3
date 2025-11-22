import requests

def clima():

    cidade = input("Digite a cidade: ")
    api_key = "493dc09413fba7cd978ea866c616bac1"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={api_key}&lang=pt_br&units=metric"


    try:
        resposta = requests.get(url)
        dados = resposta.json()


        if dados.get("cod") !=200:
            print("Cidade não encontrada!")
            return
        
        temp = dados["main"]["temp"]
        sensacao = dados["main"]["feels_like"]
        umidade = dados["main"]["humidity"]
        clima = dados["weather"][0]["description"]


        print(f"\nClima em {cidade.capitalize()}: ")
        print(f"Temperatura: {temp}°C")
        print(f"Sensação térmica: {sensacao}°C")
        print(f"Umidade {umidade}%")
        print(f"Clima {clima}")
    except:
        print("Erro ao acessar API!")

clima()