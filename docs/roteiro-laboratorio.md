# Roteiro de laboratório — versão realizada

1. Conferir que ambas as VMs pertencem à mesma rede isolada do VirtualBox, sem exposição da máquina vulnerável à rede externa. Identificar os IPs com `ip a` e testar a conectividade com quatro pacotes ICMP.
2. Verificar somente as portas do escopo do desafio com Nmap e consultar a versão e os módulos do Medusa (`medusa -V` e `medusa -d`).
3. Validar o FTP utilizando uma credencial conhecida da própria VM, consultar o diretório e a listagem e encerrar a sessão, sem modificar arquivos.
4. Abrir o DVWA, autenticar-se, identificar o nível de segurança e comparar duas respostas manuais de controle (uma credencial inválida e uma válida). Manter o nível High observado no laboratório.
5. Verificar a versão do smbclient e listar os compartilhamentos com uma credencial conhecida do laboratório. Registrar a versão do Samba e a mensagem sobre SMB1. Não confundir compartilhamentos com contas de usuários.
6. Executar o simulador offline com `python scripts/simulador.py` e os testes com `python -m unittest discover -s scripts -v` a partir da raiz do projeto.
7. Registrar as evidências, revisar as imagens para não expor dados sensíveis, documentar limitações e apresentar recomendações de mitigação.

Os comandos de rede, resultados e evidências estão descritos no [README principal](../README.md) e no [registro de testes](../results/registro-testes.md). Esta adaptação não inclui ataques automatizados contra os servidores. Desligue a VM vulnerável ao finalizar o laboratório.
