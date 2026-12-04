# Project Store Rates

Bot que atualiza automaticamente os canais do Discord com as cotações USD/BRL e USDT/BRL e, opcionalmente, a contagem de membros do servidor.

## Secrets

No GitHub, abra **Settings → Secrets and variables → Actions** e configure:

- `DISCORD_TOKEN`
- `USD_CHANNEL_ID`
- `USDT_CHANNEL_ID`
- `MEMBER_COUNT_CHANNEL_ID` (opcional; ID do canal que exibirá a contagem de membros)

Nunca compartilhe o token nem o coloque neste repositório.

## Permissões do bot

O bot precisa de **Manage Channels (Gerenciar canais)** e acesso aos canais que serão renomeados.

## Contador de membros

Crie um canal de voz ou texto para o contador e adicione o ID dele ao Secret `MEMBER_COUNT_CHANNEL_ID`. O script identifica o servidor por esse canal e consulta a contagem aproximada disponibilizada pela API do Discord. O nome será atualizado no mesmo ciclo das cotações, a cada 10 minutos. A contagem é aproximada e não muda instantaneamente quando alguém entra ou sai.

## Funcionamento

- Atualização automática programada a cada 10 minutos.
- Execução manual em **Actions → Project Store Rates → Run workflow**.
- O GitHub pode atrasar execuções agendadas.
- Em repositórios públicos, workflows agendados podem ser desativados após 60 dias sem atividade no repositório.

## Fontes

- USD/BRL: Frankfurter.
- USDT/BRL: CoinGecko.
- Membros: API do Discord.
