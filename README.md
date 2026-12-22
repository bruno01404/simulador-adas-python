# Safedrive — simulador ADAS em Python

O Safedrive usa a mediana das leituras de radar, lidar e câmera para estimar a distância até o carro da frente. Também verifica a distância até cada faixa lateral. O alerta mais grave define o aviso final.

No projeto N1, o desafio era fazer esses cálculos com funções e condicionais. Em [main.py](main.py), a função `mediana` encontra o valor central por comparações, sem listas, tuplas, laços ou funções de ordenação.

## O que muda quando um sensor destoa?

No exemplo do portfólio, os sensores indicam **38, 40 e 120 metros**. A média é 66 m e a mediana é 40 m. Essa escolha reduz a influência de uma leitura muito diferente das outras duas.

![No exemplo do simulador a mediana de 40 m fica abaixo do limite de 45,48 m. A média de 66 m ficaria acima.](leituras.png)

O carro a 72 km/h se aproxima de outro a 54 km/h. No modo esportivo, com atrito de 0,8, a distância segura é **45,48 m**. São 20 m de reação e cerca de 25,48 m de frenagem. A mediana gera um aviso de **atenção**. Se usássemos a média, o sistema indicaria uma situação segura.

A frenagem automática de emergência (AEB) só é acionada na simulação quando há aproximação e a distância validada fica abaixo da metade da distância segura. A partir de 80 km/h, cada km/h adicional aumenta a margem lateral de 0,50 m em 0,01 m. Os primeiros 0,20 m a partir dessa margem são uma zona de atenção.

## Como reproduzir

Na pasta do projeto, use Python 3.8 ou mais recente. Não é preciso instalar bibliotecas.

No Windows, pelo PowerShell

```powershell
Get-Content exemplo.txt | python main.py
```

No Linux ou macOS

```sh
python3 main.py < exemplo.txt
```

O [arquivo de exemplo](exemplo.txt) contém nove valores, um por linha. Para inserir os dados à mão, execute `python main.py` e siga esta ordem.

| Linhas | Entrada | Exemplo |
| --- | --- | --- |
| 1 e 2 | Velocidades do carro atual e do carro à frente em km/h | 72 e 54 |
| 3 a 5 | Leitura dos três sensores em metros | 38, 40 e 120 |
| 6 | Coeficiente de atrito positivo | 0.8 |
| 7 | Modo de condução | 1 |
| 8 e 9 | Distâncias às faixas esquerda e direita em metros | 1 e 1 |

Use ponto para separar decimais. O modo 1 considera um segundo de reação, o 2 considera um segundo e meio e o 3 considera dois segundos.

### Saída esperada

```text
Distância validada: 40.00 m
Distância segura: 45.48 m
Status frontal: ATENCAO
AEB: não acionado
Margem lateral exigida: 0.50 m
Faixa esquerda: NORMAL
Faixa direita: NORMAL
STATUS GERAL: ATENCAO
```

Experimente trocar apenas a oitava linha por `0.3`. A faixa esquerda passa a exigir intervenção e o alerta lateral ganha prioridade sobre o aviso frontal.

## Código e testes

Rode `python -m unittest -v` na pasta do projeto. Os [sete testes automatizados](test_simulador.py) conferem os seis cenários do enunciado, o exemplo do portfólio, leituras repetidas, limites dos alertas e prioridade da intervenção crítica. O programa do N1 pode ser executado sem o arquivo de testes.

Este exercício acadêmico usa entradas digitadas e regras simplificadas. Não foi desenvolvido para uso em veículos reais. O programa pressupõe entradas válidas, inclusive atrito maior que zero e modo de 1 a 3.

## Créditos

O Prof. Dr. Alexandre dos Santos Mignon propôs o projeto N1 na disciplina de **Algoritmos e Programação I**, do curso de Ciência da Computação da Universidade Presbiteriana Mackenzie.

O professor Mignon ministrou a disciplina com a Profa. Ma. Paula Leite.

**Equipe da entrega original**  
Bruno Henrique do Nascimento Marciano, Eric Patrick Custódio e Luna Pelegrini Toledo.

Na revisão para o portfólio, separamos o cálculo da margem e o acionamento do AEB para evitar retornos em tuplas. Também ajustamos as comparações nos limites das faixas e o formato da saída. A revisão, a documentação e os testes tiveram auxílio de IA.
