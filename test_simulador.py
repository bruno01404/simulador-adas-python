"""Testes de entrada e saída do exercício. Execute com python -m unittest -v."""

import subprocess
import sys
import unittest
from pathlib import Path


PASTA = Path(__file__).resolve().parent


def simular(leituras=(38, 40, 120), frente=54, esquerda=1, direita=1, modo=1):
    dados = [72, frente, *leituras, 0.8, modo, esquerda, direita]
    resultado = subprocess.run(
        [sys.executable, "-X", "utf8", str(PASTA / "main.py")],
        input="".join(f"{valor}\n" for valor in dados),
        capture_output=True,
        encoding="utf-8",
        check=True,
        timeout=5,
    )
    return dict(linha.split(": ", 1) for linha in resultado.stdout.splitlines())


class TestSimulador(unittest.TestCase):
    def test_leitura_extrema(self):
        saida = simular()
        self.assertEqual(saida["Distância validada"], "40.00 m")
        self.assertEqual(saida["Distância segura"], "45.48 m")
        self.assertEqual(saida["STATUS GERAL"], "ATENÇÃO")
        self.assertEqual(saida["AEB"], "NÃO ACIONADO")

    def test_ordem_dos_sensores(self):
        self.assertEqual(simular((120, 38, 40)), simular())

    def test_duas_leituras_iguais(self):
        self.assertEqual(simular((40, 40, 120))["Distância validada"], "40.00 m")

    def test_veiculos_na_mesma_velocidade(self):
        self.assertEqual(simular(frente=72)["Status frontal"], "SEGURO")

    def test_frenagem_simulada(self):
        saida = simular((12, 11, 9))
        self.assertEqual(saida["Status frontal"], "RISCO DE COLISÃO")
        self.assertEqual(saida["AEB"], "ACIONADO")

    def test_prioridade_do_alerta_lateral(self):
        saida = simular(esquerda=0.30)
        self.assertEqual(saida["Status frontal"], "ATENÇÃO")
        self.assertEqual(saida["Faixa esquerda"], "PERIGO DE INVASÃO")
        self.assertEqual(saida["STATUS GERAL"], "INTERVENÇÃO CRÍTICA EXIGIDA")

    def test_limite_lateral_exato(self):
        self.assertEqual(simular(direita=0.50)["Faixa direita"], "ATENÇÃO")


if __name__ == "__main__":
    unittest.main()
