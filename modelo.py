#pip install pulp
import pulp

#Dados do Problema
fabricas = ['Fabrica_1', 'Fabrica_2', 'Fabrica_3']
depositos = ['Deposito_1', 'Deposito_2', 'Deposito_3']

producao = {
    'Fabrica_1': 2000,
    'Fabrica_2': 2000,
    'Fabrica_3': 2000
}

capacidade = {
    'Deposito_1': 3000,
    'Deposito_2': 3000,
    'Deposito_3': 1500
}

custos = {
    'Fabrica_1': {'Deposito_1': 4, 'Deposito_2': 2, 'Deposito_3': 6},
    'Fabrica_2': {'Deposito_1': 8, 'Deposito_2': 2, 'Deposito_3': 4},
    'Fabrica_3': {'Deposito_1': 4, 'Deposito_2': 4, 'Deposito_3': 4}
}

#Modelo
problema = pulp.LpProblem("Minimizacao_Custo_Transporte", pulp.LpMinimize)

# Variáveis de Decisão
rotas = pulp.LpVariable.dicts("Rota", (fabricas, depositos), 0, None, pulp.LpInteger)

#Função Objetivo
problema += pulp.lpSum([rotas[f][d] * custos[f][d] for f in fabricas for d in depositos]), "Custo_Total"

# Restrição de Produção 
for f in fabricas:
    problema += pulp.lpSum([rotas[f][d] for d in depositos]) == producao[f], f"Producao_{f}"

# Restrição de Capacidade
for d in depositos:
    problema += pulp.lpSum([rotas[f][d] for f in fabricas]) <= capacidade[d], f"Capacidade_{d}"

# Solução do Problema
problema.solve()
if pulp.LpStatus[problema.status] == 'Optimal':
    for f in fabricas:
        for d in depositos:
            quantidade = rotas[f][d].varValue
            if quantidade > 0:
                custo_unitario = custos[f][d]
                custo_rota = quantidade * custo_unitario
                
                fabrica_nome = f.replace('_', ' ')
                deposito_nome = d.replace('_', ' ')
                
                print(f"Transporte feito da {fabrica_nome} até o {deposito_nome} custou {custo_rota:,.0f} (R${custo_unitario} por t)")
    
    custo_total = pulp.value(problema.objective)
    print(f"Menor custo possível: {custo_total:,.0f}")
else:
    print(f"Não foi encontrada uma solução ótima. Status: {pulp.LpStatus[problema.status]}")



"""
saída:

Transporte feito da Fabrica 1 até o Deposito 2 custou 4,000 (R$2 por t)
Transporte feito da Fabrica 2 até o Deposito 2 custou 2,000 (R$2 por t)
Transporte feito da Fabrica 2 até o Deposito 3 custou 4,000 (R$4 por t)
Transporte feito da Fabrica 3 até o Deposito 1 custou 8,000 (R$4 por t)
Menor custo possível: 18,000

"""
