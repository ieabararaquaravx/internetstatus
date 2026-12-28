# IEAB Internet Status

Painel público de disponibilidade das portas TCP 8443 dos links Algar e Vivo. Não mede velocidade, perda de pacotes ou navegação. Nenhuma senha é armazenada ou utilizada.

## Instalação
1. No GitHub da organização/usuário `ieabararaquaravx`, crie o repositório público `internetstatus`.
2. Envie o **conteúdo** deste pacote para a raiz da branch `main`, incluindo `.github/workflows/monitor.yml`.
3. Em **Settings > Actions > General > Workflow permissions**, habilite **Read and write permissions**, caso o workflow não consiga gravar `status.json`.
4. Em **Settings > Pages > Build and deployment > Source**, selecione **GitHub Actions**.
5. Em **Actions > Monitorar links e publicar site > Run workflow**, execute uma vez.
6. Abra `https://ieabararaquaravx.github.io/internetstatus/` após a publicação.

O agendamento é a cada 5 minutos, mas pode atrasar. O histórico conserva até 288 amostras. Se as verificações externas forem bloqueadas por firewall ou whitelist do ER605, o resultado será indisponível mesmo com o link funcionando. Não abra o acesso administrativo a toda a internet para corrigir isso; prefira monitoramento por agente interno ou endpoint dedicado.

**Segurança:** expor o login do roteador na internet aumenta o risco de ataques. Prefira VPN para administração e use um serviço de monitoramento dedicado para status público.
