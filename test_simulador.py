"""Testes do portfólio, separados da implementação do projeto N1."""

import subprocess
import sys
import unittest
from pathlib import Path

import main

PASTA = Path(__file__).resolve().parent


def simular(leituras=(38, 40, 120), frente=54, esquerda=1, direita=1, modo=1,
            velocidade=72, atrito=0.8):
    dados = [velocidade, frente, *leituras, atrito, modo, esquerda, direita]
    resultado = subprocess.run(
        [sys.executable, "-X", "utf8", str(PASTA / "main.py")],
        input="".join(f"{valor}\n" for valor in dados),
        capture_output=True,
        encoding="utf-8",
        check=True,
        timeout=5,
    )
    return resultado.stdout.splitlines()


class TestSimulador(unittest.TestCase):
    def test_seis_cenarios_do_enunciado(self):
        # Cada caso define as nove entradas e os oito campos esperados.
        casos = [
            ((60, 60, 60, 62, 58, .8, 2, .8, .8),
             ("60.00", "42.70", "SEGURO", "não acionado", "0.50", "NORMAL", "NORMAL", "NORMAL")),
            ((80, 60, 50, 45, 55, .8, 2, .8, .8),
             ("50.00", "64.80", "ATENCAO", "não acionado", "0.50", "NORMAL", "NORMAL", "ATENCAO")),
            ((100, 70, 35, 40, 45, .4, 3, .8, 1.2),
             ("40.00", "153.87", "RISCO DE COLISAO", "ACIONADO", "0.70",
              "ATENCAO", "NORMAL", "INTERVENCAO CRITICA EXIGIDA")),
            ((90, 100, 20, 18, 22, .8, 1, .4, .9),
             ("20.00", "64.82", "SEGURO", "não acionado", "0.60",
              "PERIGO DE INVASAO", "NORMAL", "INTERVENCAO CRITICA EXIGIDA")),
            ((100, 90, 100, 80, 90, .8, 1, .7, .9),
             ("90.00", "76.94", "SEGURO", "não acionado", "0.70", "ATENCAO", "NORMAL", "ATENCAO")),
            ((60, 50, 100, 30, 70, .8, 1, 1, 1),
             ("70.00", "34.36", "SEGURO", "não acionado", "0.50", "NORMAL", "NORMAL", "NORMAL")),
        ]
        for numero, (dados, esperado) in enumerate(casos, 1):
            with self.subTest(caso=numero):
                v, frente, radar, lidar, camera, atrito, modo, esq, dir_ = dados
                saida = simular((radar, lidar, camera), frente, esq, dir_, modo, v, atrito)
                self.assertEqual(saida, [
                    f"Distância validada: {esperado[0]} m",
                    f"Distância segura: {esperado[1]} m",
                    f"Status frontal: {esperado[2]}",
                    f"AEB: {esperado[3]}",
                    f"Margem lateral exigida: {esperado[4]} m",
                    f"Faixa esquerda: {esperado[5]}",
                    f"Faixa direita: {esperado[6]}",
                    f"STATUS GERAL: {esperado[7]}",
                ])

    def test_leitura_extrema(self):
        saida = simular()
        self.assertIn("Distância validada: 40.00 m", saida)
        self.assertIn("Distância segura: 45.48 m", saida)
        self.assertIn("STATUS GERAL: ATENCAO", saida)
        self.assertIn("AEB: não acionado", saida)
        self.assertEqual(simular((38, 40, 200)), saida)

    def test_ordem_e_repeticao_dos_sensores(self):
        self.assertEqual(simular((120, 38, 40)), simular())
        self.assertEqual(simular((40, 40, 120)), simular())

    def test_veiculos_na_mesma_velocidade(self):
        self.assertIn("Status frontal: SEGURO", simular(frente=72))

    def test_limites_frontais_e_frenagem(self):
        self.assertEqual(main.colisaofun(1, 40, 40), "SEGURO")
        self.assertEqual(main.colisaofun(1, 20, 40), "ATENCAO")
        self.assertEqual(main.colisaofun(1, 19.99, 40), "RISCO DE COLISAO")
        self.assertIn("AEB: ACIONADO", simular((12, 11, 9)))

    def test_prioridade_do_alerta_lateral(self):
        saida = simular(esquerda=0.30)
        self.assertIn("Status frontal: ATENCAO", saida)
        self.assertIn("Faixa esquerda: PERIGO DE INVASAO", saida)
        self.assertIn("STATUS GERAL: INTERVENCAO CRITICA EXIGIDA", saida)

    def test_limites_laterais(self):
        for velocidade, margem, fim in [(80, .50, .70), (87, .57, .77), (92, .62, .82)]:
            with self.subTest(velocidade=velocidade):
                saida = simular(velocidade=velocidade, esquerda=margem, direita=fim)
                self.assertIn("Faixa esquerda: ATENCAO", saida)
                self.assertIn("Faixa direita: NORMAL", saida)


if __name__ == "__main__":
    unittest.main()
