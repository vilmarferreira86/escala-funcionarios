
import random
import matplotlib.pyplot as plt

# Parâmetros iniciais
NUM_FUNCIONARIOS = 10
DIAS = 7
TURNOS_POR_DIA = 3  # manhã, tarde e noite

POPULACAO_SIZE = 150
NUM_GERACOES = 300
TAXA_MUTACAO = 0.3

# Geração de escala aleatória (indivíduo)
def gerar_individuo():
    return [random.randint(0, NUM_FUNCIONARIOS - 1) for _ in range(DIAS * TURNOS_POR_DIA)]

# Contagem de turnos por funcionário
def contar_turnos(individuo):
    contagem = {f: 0 for f in range(NUM_FUNCIONARIOS)}
    for funcionario in individuo:
        contagem[funcionario] += 1
    return contagem

# Função de avaliação (fitness) aprimorada
def avaliar(individuo):
    pontuacao = 0
    usados = set(individuo)
    contagem = contar_turnos(individuo)

    # Diversidade entre turnos no mesmo dia
    for dia in range(DIAS):
        turnos = set()
        for t in range(TURNOS_POR_DIA):
            turnos.add(individuo[dia * TURNOS_POR_DIA + t])
        pontuacao += len(turnos)  # mais diversidade, mais pontos

    # Bônus se todos forem usados
    if len(usados) == NUM_FUNCIONARIOS:
        pontuacao += 10  # bônus maior

    # Penalidade por carga desequilibrada
    for qtd in contagem.values():
        if qtd < 2:
            pontuacao -= 5  # penalidade forte por ausência
        elif qtd > 6:
            pontuacao -= 3  # penalidade por sobrecarga

    return pontuacao

# Seleção
def selecionar(populacao):
    return sorted(populacao, key=lambda x: avaliar(x), reverse=True)[:2]

# Cruzamento
def cruzar(pais):
    corte = random.randint(1, len(pais[0]) - 2)
    filho = pais[0][:corte] + pais[1][corte:]
    return filho

# Mutação
def mutar(individuo):
    novo = individuo[:]
    if random.random() < TAXA_MUTACAO:
        pos = random.randint(0, len(individuo) - 1)
        novo[pos] = random.randint(0, NUM_FUNCIONARIOS - 1)
    return novo

# Solução aleatória fixa para comparação
def gerar_populacao_aleatoria():
    return [gerar_individuo() for _ in range(POPULACAO_SIZE)]

def avaliar_populacao(populacao):
    avaliacoes = [avaliar(ind) for ind in populacao]
    melhor = max(avaliacoes)
    media = sum(avaliacoes) / len(avaliacoes)
    return melhor, media

# Execução do algoritmo genético
def executar_genetico():
    populacao = [gerar_individuo() for _ in range(POPULACAO_SIZE)]
    melhores = []
    medias = []

    for gen in range(NUM_GERACOES):
        avaliacoes = [avaliar(ind) for ind in populacao]
        melhores.append(max(avaliacoes))
        medias.append(sum(avaliacoes) / len(avaliacoes))

        nova_populacao = []
        for _ in range(POPULACAO_SIZE):
            pais = selecionar(populacao)
            filho = cruzar(pais)
            filho = mutar(filho)
            nova_populacao.append(filho)
        populacao = nova_populacao

    melhor_final = max(populacao, key=avaliar)
    print("Melhor escala encontrada:", melhor_final)
    return melhores, medias

# Geração dos dados
melhores_genetico, medias_genetico = executar_genetico()
populacao_aleatoria = gerar_populacao_aleatoria()
melhor_aleatorio, media_aleatorio = avaliar_populacao(populacao_aleatoria)
melhores_aleatoria = [melhor_aleatorio] * NUM_GERACOES
medias_aleatoria = [media_aleatorio] * NUM_GERACOES

# Geração do gráfico comparativo
plt.figure(figsize=(10, 6))
plt.plot(melhores_genetico, label='Melhor - Genético', color='blue', linewidth=2)
plt.plot(medias_genetico, label='Média - Genético', color='blue', linestyle='--')
plt.plot(melhores_aleatoria, label='Melhor - Aleatória (fixa)', color='red', linewidth=2)
plt.plot(medias_aleatoria, label='Média - Aleatória (fixa)', color='red', linestyle='--')
plt.xlabel('Geração')
plt.ylabel('Avaliação (Fitness)')
plt.title('Comparativo: Algoritmo Genético vs Solução Aleatória Fixa')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_comparativo.png")
plt.show()

# Gráfico de diferença entre melhor genético e melhor aleatório
diferenca_melhor = [g - melhor_aleatorio for g in melhores_genetico]
plt.figure(figsize=(10, 6))
plt.plot(diferenca_melhor, label='Diferença: Melhor Genético - Aleatório', color='green', linewidth=2)
plt.xlabel('Geração')
plt.ylabel('Diferença de Avaliação')
plt.title('Evolução da Diferença entre Genético e Aleatório')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafico_diferenca.png")
plt.show()
