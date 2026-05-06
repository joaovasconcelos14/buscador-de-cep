import requests

while True: 

    print("*Buscador de CEP*")
    cep = input("Digite o Seu CEP ")

    response = requests.get("https://viacep.com.br/ws/"+cep+"/json/")
    dados = response.json()

    logradouro = str(dados['logradouro'])
    bairro = str(dados['bairro'])
    estado = str(dados['estado'])
    regiao = str(dados['regiao'])
    ddd = int(dados['ddd'])

    print("Logradouro: ", logradouro)
    print("Bairro: ", bairro)
    print("Estado: ", estado)
    print("Região: ", regiao)
    print("DDD: ", ddd)


    continuar = input("Fazer uma nova busca? (S/N): ")

    if continuar != "S":
        break