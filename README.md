# Simulador de assistência à condução

O simulador processa leituras de três sensores, calcula a distância de referência e combina os alertas de colisão e de saída de faixa. O risco mais grave define o aviso final.

## O que muda quando um sensor destoa?

Com leituras de **38, 40 e 120 metros**, a média é 66 m. A mediana é 40 m. Essa escolha reduz a influência de uma leitura muito diferente das outras duas.

![No exemplo do simulador a mediana de 40 m fica abaixo do limite de 45,48 m. A média de 66 m ficaria acima.](leituras.png)

Com os carros a 72 e 54 km/h, o limite calculado é 45,48 m. Usando a mediana, o programa exibe **ATENÇÃO**. Com a média, o alerta frontal mudaria para **SEGURO**.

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
Status frontal: ATENÇÃO
AEB: NÃO ACIONADO
Margem lateral exigida: 0.50 m
Faixa esquerda: NORMAL
Faixa direita: NORMAL
STATUS GERAL: ATENÇÃO
```

AEB indica a frenagem automática simulada. Experimente trocar apenas a oitava linha por `0.3`. A faixa esquerda passa a exigir intervenção e o alerta lateral ganha prioridade sobre o aviso frontal.

## Código e testes

Em [main.py](main.py), a função `mediana` escolhe a leitura central e `geralfun` combina os alertas. Para executar os [sete testes](test_simulador.py), rode `python -m unittest -v` na pasta do projeto. Os casos incluem leituras repetidas, mudança da ordem dos sensores e prioridades dos alertas.

Este exercício acadêmico usa entradas digitadas e regras simplificadas. Não foi desenvolvido para uso em veículos reais. A versão original pressupõe entradas válidas, inclusive atrito maior que zero.

## Créditos

O Prof. Dr. Alexandre dos Santos Mignon propôs este projeto na disciplina de **Algoritmos de Programação**, do curso de Ciência da Computação da Universidade Presbiteriana Mackenzie.

O professor Mignon ministrou a disciplina com a Profa. Ma. Paula Leite.

**Equipe da entrega original**  
Bruno Henrique do Nascimento Marciano, Eric Patrick Custódio e Luna Pelegrini Toledo.

A documentação e os testes foram acrescentados na preparação do portfólio, com auxílio de IA.
