# Project Store Rates

Bot que atualiza automaticamente dois canais do Discord com as cotações USD/BRL e USDT/BRL.

## Secrets obrigatórios

No GitHub, abra **Settings → Secrets and variables → Actions** e confirme que existem estes três Repository Secrets:

- `DISCORD_TOKEN`
- `USD_CHANNEL_ID`
- `USDT_CHANNEL_ID`

Não compartilhe o token e nunca o coloque neste repositório.

## Permissões no Discord

O bot precisa da permissão **Manage Channels (Gerenciar canais)** e acesso aos dois canais. Os IDs devem ser numéricos e corresponder aos canais corretos.

## Funcionamento

- Atualização automática programada a cada 10 minutos.
- Também é possível iniciar uma execução manual em **Actions → Project Store Rates → Run workflow**.
- O GitHub pode atrasar execuções agendadas.
- Em repositórios públicos, o GitHub pode desativar workflows agendados após 60 dias sem atividade no repositório.

## Fontes de cotação

- USD/BRL: Frankfurter.
- USDT/BRL: CoinGecko.

As cotações são referências fornecidas por serviços externos e podem sofrer atrasos ou indisponibilidade.
