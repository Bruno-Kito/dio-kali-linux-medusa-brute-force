"""Simulador offline de eventos de autenticação; não usa rede."""
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ler_lista(nome):
    return [linha.strip() for linha in (ROOT / "wordlists" / nome).read_text(encoding="utf-8").splitlines() if linha.strip()]


class AutenticacaoFicticia:
    def __init__(self, contas, limite=None):
        self.contas = contas
        self.limite = limite
        self.falhas = defaultdict(int)

    def tentar(self, usuario, senha):
        if self.limite is not None and self.falhas[usuario] >= self.limite:
            return "BLOQUEADO"
        if usuario in self.contas and self.contas[usuario] == senha:
            self.falhas[usuario] = 0
            return "SUCESSO"
        self.falhas[usuario] += 1
        return "FALHA"


def mostrar(cenario, pares, contas, limite=None):
    print(f"\n{cenario} | limite: {limite if limite is not None else 'sem limite'}")
    autenticacao = AutenticacaoFicticia(contas, limite)
    for i, (usuario, senha) in enumerate(pares, 1):
        resultado = autenticacao.tentar(usuario, senha)
        print(f"{i:02d} | conta={usuario} | resultado={resultado}")


def main():
    usuarios = ler_lista("usuarios.txt")
    senhas = ler_lista("senhas.txt")
    # Credenciais deliberadamente fictícias, não usadas em sistemas reais.
    contas = {"lab_ana": "demo04", "lab_bruno": "demo01", "lab_carla": "demo03"}
    dicionario = [("lab_ana", senha) for senha in senhas]
    spraying = [(usuario, "demo01") for usuario in usuarios]
    mostrar("FTP (modelo de dicionário)", dicionario, contas)
    mostrar("WEB (modelo de formulário sem limitação)", dicionario, contas)
    mostrar("WEB (modelo de formulário com limitação)", dicionario, contas, limite=3)
    mostrar("SMB (modelo de password spraying)", spraying, contas, limite=3)
    print("\nSimulação local concluída. Nenhum serviço de rede foi acessado.")


if __name__ == "__main__":
    main()
