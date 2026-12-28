# IEAB Internet Status - histórico de 90 dias

Substitua `index.html`, `probe.py` e `.github/workflows/monitor.yml` pelos arquivos deste pacote. **Não substitua o `status.json` existente**, pois o script migrará o histórico atual na primeira execução. Não precisa enviar a pasta `data`: o monitor criará os JSON mensais automaticamente.

1. GitHub Actions: Settings > Actions > General > Workflow permissions: Read and write permissions.
2. GitHub Pages: manter Deploy from a branch, `main`, `/ (root)`.
3. Executar `Monitorar links e publicar site` manualmente uma vez. Conferir os arquivos `data/AAAA-MM.json`.
4. O painel lê os arquivos mensais. O GitHub Pages precisa republicar os commits do bot; caso não aconteça, será necessário adicionar publicação explícita no workflow.

Cada arquivo `data/AAAA-MM.json` contém amostras compactas `[epoch_utc, algar_up, algar_ms, vivo_up, vivo_ms]`. O script remove amostras mais antigas que 90 dias dos arquivos ativos. O Git mantém versões antigas no histórico de commits. O cron do GitHub Actions é de melhor esforço e não garante periodicidade exata. O gráfico usa lacunas para intervalos sem medição superiores a 20 minutos.
