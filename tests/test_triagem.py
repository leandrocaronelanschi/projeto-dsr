import unittest
from src.triagem import encaminhar


CASOS = [
    ("LÂMPADA apagada", "iluminação"),
    ("Retirar entulho", "limpeza"),
    ("Buraco ao lado do poste", "revisão"),
    ("Solicito atendimento", "revisão"),
    ("", "revisão"),
    ("Apostei ontem", "revisão"),
]

class TestTriagem(unittest.TestCase):
    def test_encaminhamento(self):
        for texto, esperado in CASOS:
            with self.subTest(texto=texto):
                self.assertEqual(encaminhar(texto), esperado)
