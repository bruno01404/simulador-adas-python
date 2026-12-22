"""Safedrive — exercício de Algoritmos e Programação I, projeto N1."""


def mediana(sensor1, sensor2, sensor3):
    if sensor2 <= sensor1 <= sensor3 or sensor3 <= sensor1 <= sensor2:
        return sensor1
    if sensor1 <= sensor2 <= sensor3 or sensor3 <= sensor2 <= sensor1:
        return sensor2
    return sensor3


def modofun(modo):
    if modo == 1:
        return 1.0
    if modo == 2:
        return 1.5
    return 2.0


def distancia(velocidade_ms, tempo, atrito):
    reacao = velocidade_ms * tempo
    frenagem = velocidade_ms**2 / (2 * atrito * 9.81)
    return reacao + frenagem


def colisaofun(velocidade_relativa, distancia_validada, distancia_segura):
    if velocidade_relativa <= 0 or distancia_validada >= distancia_segura:
        return "SEGURO"
    if distancia_validada >= distancia_segura / 2:
        return "ATENCAO"
    return "RISCO DE COLISAO"


def frenagem_automatica(status_frontal):
    if status_frontal == "RISCO DE COLISAO":
        return "ACIONADO"
    return "não acionado"


def margem_lateral(velocidade_kmh):
    if velocidade_kmh <= 80:
        return 0.50
    # Elimina resíduos de ponto flutuante sem arredondar a leitura do sensor.
    return round(0.50 + (velocidade_kmh - 80) * 0.01, 12)


def faixas(distancia_lateral, margem):
    if distancia_lateral < margem:
        return "PERIGO DE INVASAO"
    if distancia_lateral < round(margem + 0.20, 12):
        return "ATENCAO"
    return "NORMAL"


def geralfun(esquerda, direita, frontal):
    if (
        frontal == "RISCO DE COLISAO"
        or esquerda == "PERIGO DE INVASAO"
        or direita == "PERIGO DE INVASAO"
    ):
        return "INTERVENCAO CRITICA EXIGIDA"
    if frontal == "ATENCAO" or esquerda == "ATENCAO" or direita == "ATENCAO":
        return "ATENCAO"
    return "NORMAL"


def chama():
    velocidade_kmh = float(input())
    frente_kmh = float(input())
    radar = float(input())
    lidar = float(input())
    camera = float(input())
    atrito = float(input())
    modo = int(input())
    distancia_esquerda = float(input())
    distancia_direita = float(input())

    velocidade_ms = velocidade_kmh / 3.6
    velocidade_relativa = velocidade_ms - frente_kmh / 3.6
    validada = mediana(radar, lidar, camera)
    segura = distancia(velocidade_ms, modofun(modo), atrito)
    frontal = colisaofun(velocidade_relativa, validada, segura)
    aeb = frenagem_automatica(frontal)
    margem = margem_lateral(velocidade_kmh)
    esquerda = faixas(distancia_esquerda, margem)
    direita = faixas(distancia_direita, margem)
    geral = geralfun(esquerda, direita, frontal)

    print(f"Distância validada: {validada:.2f} m")
    print(f"Distância segura: {segura:.2f} m")
    print(f"Status frontal: {frontal}")
    print(f"AEB: {aeb}")
    print(f"Margem lateral exigida: {margem:.2f} m")
    print(f"Faixa esquerda: {esquerda}")
    print(f"Faixa direita: {direita}")
    print(f"STATUS GERAL: {geral}")


if __name__ == "__main__":
    chama()
