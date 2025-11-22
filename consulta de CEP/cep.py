import requests

def consulta_cep():
    cep = input("Digite o CEP (apenas números): ")

    if len(cep) != 8 or not cep.isdigit():
        print("CEP inválido! Deve conter 8 números.")
        return
    
    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        resposta = requests.get(url)
        dados = resposta.json()

        if "erro" in dados:
            print("CEP não encontrado!")
            return
        
        print("\n===Resultado===")
        print("Logradouro:", dados ["logradouro"])
        print("Complemento:", dados["complemento"])
        print("Bairro:", dados["bairro"])
        print("Cidade:", dados["localidade"])
        print("Estado:", dados["uf"])
        print("DDD:", dados["ddd"])

    except:
        print("Erro ao acessar API!")

consulta_cep()