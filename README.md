# Simulação de ataques de força bruta com Kali Linux e Medusa

Projeto desenvolvido para o desafio do Bootcamp Santander Cibersegurança — DIO.

**Autor:** Bruno Kenji Kito  
**Data dos testes:** 11/12/2026  
**Status:** laboratório validado, simulação offline e testes unitários concluídos.

## 1. Introdução

O projeto tem como objetivo compreender os riscos relacionados à autenticação em serviços de rede e estudar técnicas de força bruta, ataques de dicionário e password spraying. Para isso, utilizei um ambiente virtual com Kali Linux e Metasploitable 2, incluindo a aplicação DVWA. Realizei testes de conectividade, reconhecimento de portas e validações manuais de acesso aos serviços FTP, HTTP e SMB.

Conforme a flexibilidade prevista no enunciado da DIO, adaptei a etapa de automação para um simulador em Python que utiliza contas e senhas fictícias, sem enviar requisições pela rede. O Medusa foi utilizado para verificar sua versão e os módulos instalados, mas não para realizar tentativas automatizadas contra os serviços. Essa distinção é mantida ao longo de toda a documentação.

## 2. Objetivos

- Configurar e verificar a comunicação entre máquinas virtuais.
- Identificar portas abertas e conhecer os módulos do Medusa.
- Compreender a autenticação nos serviços FTP, WEB e SMB.
- Comparar padrões de tentativas de autenticação e o efeito de uma política de bloqueio.
- Registrar evidências e apresentar medidas de prevenção e mitigação.

## 3. Ambiente e ferramentas

| Componente | Finalidade ou versão observada |
| --- | --- |
| Oracle VirtualBox | Virtualização do laboratório |
| Kali Linux | Estação de auditoria |
| Metasploitable 2 | Máquina intencionalmente vulnerável |
| DVWA | Aplicação web educacional |
| Nmap | 7.99 — identificação de portas |
| Medusa | 2.3 — estudo dos módulos |
| smbclient | 4.24.6 — cliente SMB |
| Python 3 | Simulação offline e testes unitários |
| VS Code | Organização dos arquivos e documentação |

### 3.1. Topologia

```text
Kali Linux                       Metasploitable 2
192.168.56.102/24                192.168.56.101/24
      |                                  |
      +------ Sub-rede 192.168.56.0/24 ---+
                                 FTP / HTTP / SMB
```

A interface eth0 estava ativa em ambas as VMs. Os endereços IPv4 foram obtidos com o comando `ip a`. A verificação das configurações do VirtualBox confirmou a utilização do modo Host-only no adaptador principal de ambas as máquinas virtuais. O Kali Linux também possui um segundo adaptador configurado em Rede Interna (intnet). Essa configuração evita a exposição direta da máquina vulnerável à rede externa, desde que não exista roteamento adicional.

![Endereço IP do Metasploitable 2](images/01-ip-metasploitable.png)

![Endereço IP do Kali Linux](images/02-ip-kali.png)

#### Configuração dos adaptadores de rede

As configurações de rede foram verificadas no Oracle VirtualBox, conforme apresentado na tabela abaixo.

| Máquina virtual | Adaptador 1 | Adaptador 2 |
| --- | --- | --- |
| Kali Linux | Host-only | Rede interna (intnet) |
| Metasploitable 2 | Host-only | Não identificado como ativo |

O modo Host-only permite a comunicação entre as máquinas virtuais e o computador hospedeiro, sem acesso direto à rede externa, desde que não exista roteamento adicional.

**Evidências da configuração de rede:**

![Configuração de rede do Metasploitable 2](images/19-rede-metasploitable.png)

![Adaptador 1 do Kali Linux](images/20-rede-kali.png)

![Adaptador 2 do Kali Linux](images/21-rede-kali-adaptador2.png)

### 3.2. Teste de conectividade

No Kali Linux, executei:

```bash
ping -c 4 192.168.56.101
```

Foram transmitidos e recebidos quatro pacotes, sem perdas. A latência média foi de 31,884 ms. O teste confirmou a comunicação entre as máquinas, mas não comprova por si só o isolamento da rede.

![Teste de conectividade](images/03-teste-conectividade.png)

### 3.3. Identificação das portas

```bash
nmap -p 21,80,139,445 192.168.56.101
```

| Porta | Estado | Serviço indicado pelo Nmap |
| --- | --- | --- |
| 21/TCP | open | ftp |
| 80/TCP | open | http |
| 139/TCP | open | netbios-ssn |
| 445/TCP | open | microsoft-ds |

O host estava acessível e as quatro portas consultadas estavam abertas. Os nomes do Nmap correspondem às associações usuais das portas; a varredura não utilizou detecção de versão. Portas abertas não demonstram, isoladamente, a existência de uma vulnerabilidade.

![Identificação das portas com Nmap](images/04-identificacao-servicos.png)

### 3.4. Medusa

```bash
medusa -V
medusa -d
```

A versão identificada foi a 2.3. Entre os módulos exibidos estavam `ftp.mod` (2.1), `http.mod` (2.1) e `smbnt.mod` (3.0). O módulo `web-form` não foi confirmado na parte visível da listagem. A opção `-h`, inicialmente consultada, exige um endereço de host e não funciona como opção de ajuda isolada.

![Versão do Medusa](images/05-versao-medusa.png)

![Módulos disponíveis no Medusa](images/06-modulos-medusa.png)

## 4. Conceitos estudados

| Técnica | Definição |
| --- | --- |
| Força bruta | Busca sistemática de combinações possíveis de credenciais. |
| Ataque de dicionário | Teste de candidatos previamente organizados em uma lista. |
| Password spraying | Teste de uma mesma senha em diferentes contas. |
| Credential stuffing | Tentativa de reutilização de credenciais obtidas em outro contexto. |

As wordlists do projeto são exclusivamente fictícias. A simulação de força bruta utiliza uma lista curta de candidatos e, portanto, representa especificamente um ataque de dicionário.

## 5. Cenários práticos

### 5.1. FTP — autenticação e transferência de arquivos

O FTP é um protocolo de transferência de arquivos. Sua versão tradicional não criptografa credenciais nem o conteúdo transferido. No laboratório, utilizei o cliente FTP para estabelecer uma sessão com uma credencial de controle conhecida e validar o acesso:

```bash
ftp 192.168.56.101
```

O servidor informou a versão `vsFTPd 2.3.4`, solicitou a senha e retornou `230 Login successful.`. Na sessão, executei `pwd`, `ls` e `bye`. O diretório remoto informado foi `/home/msfadmin`, a listagem apresentou a pasta `vulnerable` e a mensagem `221 Goodbye.` confirmou o encerramento da conexão. Não foram alterados arquivos.

![Autenticação FTP](images/07-ftp-autenticacao-sucesso.png)

![Validação e encerramento da sessão FTP](images/08-ftp-validacao-acesso.png)

A validação demonstra que o serviço aceita credenciais conhecidas. A descoberta de senha por dicionário foi representada apenas no simulador; não houve ataque automatizado ao FTP.

### 5.2. DVWA — autenticação em formulários web

Acessei a aplicação DVWA pelo Firefox no Kali Linux, observei seu formulário de login e realizei a autenticação com uma credencial conhecida do laboratório. A conexão utilizava HTTP, sem criptografia de transporte.

![Página de login do DVWA](images/11-dvwa-pagina-login.png)

![Acesso autenticado ao DVWA](images/12-dvwa-autenticacao.png)

Na página DVWA Security, identifiquei os níveis Low, Medium e High, com High selecionado. A interface também apresentava PHPIDS v0.6. A configuração foi mantida durante os testes seguintes. O nível High, em uma aplicação propositalmente vulnerável, não representa garantia de segurança.

![Níveis de segurança do DVWA](images/13-dvwa-niveis-seguranca.png)

![Formulário Brute Force](images/14-formulario-brute-force.png)

No módulo Brute Force, fiz dois testes manuais de controle:

| Teste | Resposta observada | Resultado |
| --- | --- | --- |
| Credencial incorreta | Username and/or password incorrect. | Acesso recusado |
| Credencial válida | Welcome to the password protected area admin | Acesso permitido |

![Credencial inválida no DVWA](images/15-dvwa-autenticacao-invalida.png)

![Credencial válida no DVWA](images/16-dvwa-autenticacao-valida.png)

Esses resultados demonstram a diferença entre respostas de autenticação válida e inválida. Não comprovam a existência ou ausência de bloqueio por tentativas no DVWA; essa comparação foi feita separadamente no simulador Python. A automação de requisições HTTP não foi executada.

### 5.3. SMB — compartilhamentos e password spraying

O SMB é um protocolo utilizado para compartilhar arquivos, pastas e outros recursos pela rede. Inicialmente, verifiquei a versão do cliente SMB:

```bash
smbclient --version
```

![Versão do smbclient](images/17-versao-smbclient.png)

Em seguida, utilizei o cliente SMB com uma credencial conhecida da VM para listar compartilhamentos, sem alterar dados. O servidor apresentou a identificação `Samba 3.0.20-Debian`, o grupo `WORKGROUP` e seis recursos:

| Recurso | Tipo |
| --- | --- |
| print$ | Disk |
| tmp | Disk |
| opt | Disk |
| IPC$ | IPC |
| ADMIN$ | IPC |
| msfadmin | Disk |

![Listagem de compartilhamentos SMB](images/18-smb-recursos-compartilhados.png)

A mensagem `Reconnecting with SMB1 for workgroup listing.` indicou reconexão utilizando SMB1 para a listagem do grupo de trabalho. Isso evidencia a presença de compatibilidade com protocolo legado. A listagem de recursos não equivale à enumeração de contas nem comprova permissão de acesso a cada compartilhamento. O password spraying foi estudado exclusivamente por meio da simulação offline; não houve enumeração remota de usuários nem spraying contra o servidor.

## 6. Simulação de autenticação em Python

Os arquivos `wordlists/usuarios.txt` e `wordlists/senhas.txt` contêm dados fictícios. O script `scripts/simulador.py` utiliza esses arquivos para reproduzir eventos de sucesso, falha e bloqueio em memória, sem acessar serviços de rede.

No terminal do VS Code, executei:

```powershell
python scripts/simulador.py
```

| Modelo | Tentativas | Falhas | Sucessos | Bloqueios |
| --- | ---: | ---: | ---: | ---: |
| FTP — dicionário | 4 | 3 | 1 | 0 |
| WEB — sem limitação | 4 | 3 | 1 | 0 |
| WEB — com limitação | 4 | 3 | 0 | 1 |
| SMB — password spraying | 3 | 2 | 1 | 0 |
| **Total** | **15** | **11** | **3** | **1** |

![Wordlist e resultado da simulação offline](images/09-wordlist-e-simulacao.png)

Nos modelos FTP e WEB sem limitação, a autenticação foi bem-sucedida na quarta tentativa. No modelo WEB com proteção, a quarta tentativa foi bloqueada após três falhas. Já no modelo SMB, houve um sucesso entre três contas fictícias, apesar do limite individual por conta. Isso demonstra por que é importante combinar controles por usuário com monitoramento de padrões distribuídos de falhas. O limite de três falhas é didático, não uma política universal recomendada.

### 6.1. Testes unitários

```powershell
python -m unittest discover -s scripts -v
```

| Teste | Resultado |
| --- | --- |
| `test_bloqueio` | OK |
| `test_contas_independentes` | OK |
| `test_sucesso_e_falha` | OK |

Os três testes foram aprovados. Isso valida os comportamentos testados no código, não as proteções dos serviços reais.

![Execução dos testes unitários](images/10-testes-unitarios.png)

## 7. Medidas de prevenção e mitigação

| Serviço | Recomendações |
| --- | --- |
| FTP | Substituir FTP tradicional por SFTP ou FTPS; restringir acesso; remover credenciais padrão; monitorar falhas. |
| WEB | Implementar HTTPS, MFA, limitação de tentativas por conta e origem, armazenamento seguro de senhas e alertas de autenticação. |
| SMB | Desativar SMB1, atualizar o Samba, restringir portas e permissões, utilizar credenciais individuais e monitorar falhas distribuídas. |
| Geral | Segmentar redes, aplicar menor privilégio, manter sistemas atualizados e utilizar senhas fortes e exclusivas. |

As medidas são recomendações; não foram implantadas nos servidores reais do laboratório. A política de bloqueio foi demonstrada no simulador.

## 8. Perspectiva defensiva (SOC)

A análise de autenticação deve considerar o contexto das ocorrências. Muitas falhas em uma única conta podem indicar força bruta; falhas em diferentes contas originadas de uma mesma fonte podem indicar password spraying. Uma autenticação bem-sucedida após sucessivas falhas também merece investigação. Em um SOC, informações como horário, origem, conta, serviço e resultado auxiliam a correlação de eventos, a triagem de alertas e o encaminhamento de incidentes. Essas são hipóteses de detecção, e não alertas coletados neste laboratório.

## 9. Considerações finais

O desenvolvimento do projeto permitiu relacionar os conceitos estudados nas aulas com procedimentos práticos de identificação de serviços e validação de autenticação. A comparação entre os cenários da simulação mostrou como a ausência de limites de tentativas e a utilização de senhas previsíveis podem favorecer acessos indevidos. Também evidenciou que a proteção por conta, isoladamente, pode não ser suficiente para detectar tentativas distribuídas.

Compreendi a importância de analisar resultados de ferramentas de segurança de forma criteriosa, distinguir evidências reais de simulações e combinar diferentes medidas de proteção. O projeto reforçou meus conhecimentos em redes, segurança da informação e Python.

## 10. Organização do repositório

```text
.
├── README.md
├── docs/
│   ├── roteiro-laboratorio.md
│   └── mitigacao.md
├── images/                   # 18 evidências e índice
├── results/
│   ├── registro-testes.md
│   ├── saida-simulador.txt
│   └── testes-unitarios.txt
├── scripts/
│   ├── simulador.py
│   └── test_simulador.py
├── wordlists/
│   ├── usuarios.txt
│   ├── senhas.txt
│   └── README.md
└── .gitignore
```

Materiais complementares: [registro de testes](results/registro-testes.md), [roteiro](docs/roteiro-laboratorio.md), [mitigação](docs/mitigacao.md) e [índice de imagens](images/README.md).

## 11. Referências

- [Kali Linux — Medusa](https://www.kali.org/tools/medusa/)
- [Medusa — repositório oficial](https://github.com/jmk-foofus/medusa)
- [Rapid7 — Metasploitable 2](https://docs.rapid7.com/metasploit/metasploitable-2/)
- [DVWA — repositório oficial](https://github.com/digininja/DVWA)
- [Nmap — documentação](https://nmap.org/book/)
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP — Credential Stuffing Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html)
- [GitHub — Markdown](https://docs.github.com/pt/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

**Aviso ético:** projeto exclusivamente educacional, limitado a máquinas próprias e autorizadas. Não utilizar ferramentas de auditoria em sistemas de terceiros sem autorização expressa.
