# Registro de testes reais

**Data:** 11/12/2026  
**Kali:** 192.168.56.102/24  
**Metasploitable 2:** 192.168.56.101/24  
**Rede:** Host-only em ambas as VMs, com um segundo adaptador em Rede Interna (intnet) no Kali Linux. Configuração verificada no VirtualBox.
**Ferramentas:** Nmap 7.99, Medusa 2.3, smbclient 4.24.6.

| Procedimento | Resultado | Evidência |
| --- | --- | --- |
| `ip a` nas duas VMs | Interfaces eth0 ativas | [01](../images/01-ip-metasploitable.png), [02](../images/02-ip-kali.png) |
| `ping -c 4` ao IP do laboratório | 4/4 pacotes, 0% de perda | [03](../images/03-teste-conectividade.png) |
| Nmap nas portas 21, 80, 139 e 445 | Quatro portas abertas | [04](../images/04-identificacao-servicos.png) |
| `medusa -V` e `medusa -d` | Versão e módulos verificados | [05](../images/05-versao-medusa.png), [06](../images/06-modulos-medusa.png) |
| FTP, credencial conhecida; `pwd`, `ls`, `bye` | Login, listagem e encerramento bem-sucedidos | [07](../images/07-ftp-autenticacao-sucesso.png), [08](../images/08-ftp-validacao-acesso.png) |
| Simulador Python | 15 eventos: 11 falhas, 3 sucessos, 1 bloqueio | [09](../images/09-wordlist-e-simulacao.png) |
| Testes unitários | 3/3 aprovados | [10](../images/10-testes-unitarios.png) |
| DVWA: login e níveis de segurança | Acesso válido; nível High | [11](../images/11-dvwa-pagina-login.png), [12](../images/12-dvwa-autenticacao.png), [13](../images/13-dvwa-niveis-seguranca.png) |
| DVWA: controles manuais de login | Acesso recusado com credencial inválida e aceito com válida | [14](../images/14-formulario-brute-force.png), [15](../images/15-dvwa-autenticacao-invalida.png), [16](../images/16-dvwa-autenticacao-valida.png) |
| smbclient: versão e listagem autenticada | Seis compartilhamentos; reconexão SMB1 para grupo de trabalho | [17](../images/17-versao-smbclient.png), [18](../images/18-smb-recursos-compartilhados.png) |
| Configuração dos adaptadores no VirtualBox | Host-only em ambas as VMs e Rede Interna no segundo adaptador do Kali Linux | [19](../images/19-rede-metasploitable.png), [20](../images/20-rede-kali.png), [21](../images/21-rede-kali-adaptador2.png) |

## Limitações

Não houve tentativa automatizada de autenticação pelo Medusa, enumeração remota de usuários, nem spraying no servidor. A listagem SMB identifica compartilhamentos, não uma lista de contas. A automação e a política de bloqueio foram estudadas offline. O módulo web-form não foi confirmado na parte visível da listagem. Não houve coleta de logs de autenticação nem implementação de mitigação real nos servidores.
