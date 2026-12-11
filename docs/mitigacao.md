# Recomendações de mitigação e análise SOC

| Risco | Medida preventiva | Evidência defensiva esperada |
| --- | --- | --- |
| Senha previsível | Senhas longas e únicas, gerenciador e verificação de senhas comprometidas | Menos sucesso de candidatos comuns |
| Tentativas repetidas | Limitação por conta e origem, atrasos progressivos e bloqueios proporcionais ao risco | Falhas e eventos de limitação registrados |
| Password spraying | Correlação de falhas entre diferentes contas, MFA onde suportado e senhas exclusivas | Alerta de tentativas distribuídas |
| FTP sem criptografia | Migrar para SFTP, restringir rede e desativar FTP desnecessário | Serviço inseguro indisponível para origens não autorizadas |
| Formulário web vulnerável | MFA, limitação, mensagens genéricas, sessões seguras e armazenamento adequado de senhas | Respostas consistentes, logs e desafios adicionais quando aplicáveis |
| SMB legado | Desabilitar SMBv1 em produção, segmentar rede e limitar permissões | Acesso somente por protocolos e usuários autorizados |

## Triagem de eventos

Um analista SOC pode comparar horário, origem, conta, serviço, volume de falhas e eventual sucesso posterior. A decisão deve considerar o contexto, pois erros de digitação, sistemas automatizados e falhas de configuração também geram eventos semelhantes.

Exemplo ilustrativo: três contas recebem uma falha de autenticação em uma mesma janela de tempo, a partir de uma origem. Esse padrão merece investigação quando é incomum para a rede, mas sozinho não comprova um ataque.

O bloqueio rígido por conta pode ser abusado para impedir o acesso legítimo. Por isso, a política deve equilibrar limitação, disponibilidade, alertas e recuperação segura. Em serviços sem MFA nativo, como implementações tradicionais de FTP ou SMB, aplicar controles compensatórios de rede e identidade.

## Referências

- https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- https://cheatsheetseries.owasp.org/cheatsheets/Credential_Stuffing_Prevention_Cheat_Sheet.html
