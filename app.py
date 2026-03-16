from flask import Flask, jsonify
import datetime



app = Flask(__name__)

@app.route('/') #rota primeira pagina
def home():
    return 'Hello, World!'

# def maior_menor(n1, n2):
#     #logica if
#     n1 = int(n1)
#     n2 = int(n2)
#     if n1 > n2:
#         return f'N1 {n1} é maior que N2 {n2}'
#         "''" dados =\
#             {
#             'n1': n1,
#             'n2': n2
#         }
#         return jsonfy(dados)"''"
#     else:
#         return f'N2 {n2} é menor que N1 {n1}'


@app.route('/verificar-data/<data_entrada>')
def verificar_data(data_entrada): #função
    data_convertida = datetime.strptime(data_entrada, '%Y-%m-%d') #atribuindo valor ano, mês e dia
    agora_now = datetime.now()

    if data_convertida.date() > agora_now.date():  # if da situação
        var_situacao = f'futuro'
    elif data_convertida.date() < agora_now.date():
        var_situacao = f'passado'
    else:
        var_situacao = f'presente'

    if var_situacao == 'futuro':
        dif_dias = ((agora_now - data_convertida).days) * -1
        mes_dias = ((agora_now.month - data_convertida.month) + (
                    (agora_now.year - data_convertida.year) * 12)) * -1  # conta para calcular os dias
        dif_anos = (agora_now.year - data_convertida.year) * -1
    elif var_situacao == 'passado':
        dif_dias = (agora_now - data_convertida).days
        mes_dias = ((agora_now.month - data_convertida.month) + ((agora_now.year - data_convertida.year) * 12))
        dif_anos = agora_now.year - data_convertida.year
    else:
        dif_dias = 0
        mes_dias = 0
        dif_anos = 0

    return {  # mostrando na pag web
        "situação": var_situacao,
        "mês": mes_dias,
        "dias": dif_dias,
        "anos": dif_anos,
    }

if __name__ == '__main__':
    app.run(debug=True)