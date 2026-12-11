import unittest
from simulador import AutenticacaoFicticia


class TesteAutenticacao(unittest.TestCase):
    def test_sucesso_e_falha(self):
        auth = AutenticacaoFicticia({"lab": "demo04"})
        self.assertEqual(auth.tentar("lab", "demo01"), "FALHA")
        self.assertEqual(auth.tentar("lab", "demo04"), "SUCESSO")

    def test_bloqueio(self):
        auth = AutenticacaoFicticia({"lab": "demo04"}, limite=2)
        self.assertEqual(auth.tentar("lab", "demo01"), "FALHA")
        self.assertEqual(auth.tentar("lab", "demo02"), "FALHA")
        self.assertEqual(auth.tentar("lab", "demo04"), "BLOQUEADO")

    def test_contas_independentes(self):
        auth = AutenticacaoFicticia({"a": "demo01", "b": "demo02"}, limite=1)
        self.assertEqual(auth.tentar("a", "demo02"), "FALHA")
        self.assertEqual(auth.tentar("b", "demo02"), "SUCESSO")


if __name__ == "__main__":
    unittest.main()
