# Project Store Rates — GitHub Actions

Este projeto atualiza os nomes de dois canais do Discord com as cotações USD/BRL e USDT/BRL.

## Configuração dos Secrets

No repositório GitHub, acesse:
Settings → Secrets and variables → Actions → New repository secret.

Crie estes três Secrets (os nomes devem ser exatamente iguais):

- `DISCORD_TOKEN`: token do bot Discord.
- `USD_CHANNEL_ID`: ID do canal de dólar.
- `USDT_CHANNEL_ID`: ID do canal de USDT.

Nunca coloque o token em arquivos públicos ou em mensagens.

## Permissões do bot

O bot precisa ter a permissão **Manage Channels (Gerenciar canais)** no servidor
e acesso aos dois canais. Confirme também que os IDs são dos canais corretos.

## Execução

O workflow roda a cada 10 minutos e também pode ser iniciado manualmente em:
Actions → Atualizar cotacoes do Discord → Run workflow.

O agendamento do GitHub Actions pode sofrer atrasos. Em repositórios públicos,
workflows agendados podem ser desativados automaticamente após 60 dias sem
atividade no repositório; confira a aba Actions periodicamente.

## Fontes das cotações

- USD/BRL: Frankfurter
- USDT/BRL: CoinGecko

As cotações podem ter atraso ou indisponibilidade conforme os provedores.
