import os
import sys
import requests

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "").strip()
USD_CHANNEL_ID = os.getenv("USD_CHANNEL_ID", "").strip()
USDT_CHANNEL_ID = os.getenv("USDT_CHANNEL_ID", "").strip()
MEMBER_COUNT_CHANNEL_ID = os.getenv("MEMBER_COUNT_CHANNEL_ID", "").strip()

def stop(message):
    print(f"ERRO: {message}", file=sys.stderr)
    raise SystemExit(1)

if not DISCORD_TOKEN:
    stop("o Secret DISCORD_TOKEN não foi encontrado.")
if not USD_CHANNEL_ID.isdigit():
    stop("o Secret USD_CHANNEL_ID está ausente ou não contém um ID numérico.")
if not USDT_CHANNEL_ID.isdigit():
    stop("o Secret USDT_CHANNEL_ID está ausente ou não contém um ID numérico.")
if MEMBER_COUNT_CHANNEL_ID and not MEMBER_COUNT_CHANNEL_ID.isdigit():
    stop("o Secret MEMBER_COUNT_CHANNEL_ID deve conter apenas números.")

HEADERS = {
    "Authorization": f"Bot {DISCORD_TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "ProjectStoreRates/1.1"
}
API = "https://discord.com/api/v10"

def discord_get(url, params=None):
    response = requests.get(url, headers=HEADERS, params=params, timeout=25)
    if response.status_code == 401:
        stop("o Discord recusou o token. Confira o Secret DISCORD_TOKEN.")
    if response.status_code == 403:
        stop("o bot não tem permissão para acessar este recurso.")
    response.raise_for_status()
    return response.json()

def get_usd_brl():
    print("Buscando cotação USD/BRL...")
    response = requests.get(
        "https://api.frankfurter.dev/v1/latest",
        params={"base": "USD", "symbols": "BRL"},
        timeout=25
    )
    response.raise_for_status()
    return float(response.json()["rates"]["BRL"])

def get_usdt_brl():
    print("Buscando cotação USDT/BRL...")
    response = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "tether", "vs_currencies": "brl"},
        timeout=25
    )
    response.raise_for_status()
    return float(response.json()["tether"]["brl"])

def format_brl(value):
    return f"{value:.2f}".replace(".", ",")

def update_channel(channel_id, new_name):
    url = f"{API}/channels/{channel_id}"
    response = requests.patch(
        url,
        headers=HEADERS,
        json={"name": new_name},
        timeout=25
    )
    if response.status_code == 401:
        stop("o Discord recusou o token. Confira o Secret DISCORD_TOKEN.")
    if response.status_code == 403:
        stop("o bot não tem permissão para gerenciar este canal. Verifique Manage Channels.")
    if response.status_code == 404:
        stop(f"canal {channel_id} não encontrado. Confira o ID e o acesso do bot.")
    response.raise_for_status()
    print(f"Canal atualizado: {new_name}")

def update_member_count():
    if not MEMBER_COUNT_CHANNEL_ID:
        print("Contador de membros não configurado; pulando esta etapa.")
        return

    # Descobre o servidor pelo canal configurado, sem precisar de outro Secret.
    channel = discord_get(f"{API}/channels/{MEMBER_COUNT_CHANNEL_ID}")
    guild_id = channel.get("guild_id")
    if not guild_id:
        stop("o canal do contador não pertence a um servidor ou o ID está incorreto.")

    # Discord fornece uma contagem aproximada sem exigir a intenção privilegiada de membros.
    guild = discord_get(f"{API}/guilds/{guild_id}", params={"with_counts": "true"})
    member_count = guild.get("approximate_member_count")
    if member_count is None:
        stop("o Discord não retornou a contagem aproximada de membros.")

    update_channel(MEMBER_COUNT_CHANNEL_ID, f"👥・membros: {member_count}")
    print(f"Contagem aproximada de membros: {member_count}")

def main():
    usd = get_usd_brl()
    usdt = get_usdt_brl()

    print(f"USD/BRL: R$ {format_brl(usd)}")
    print(f"USDT/BRL: R$ {format_brl(usdt)}")

    update_channel(USD_CHANNEL_ID, f"💵・usd: R$ {format_brl(usd)}")
    update_channel(USDT_CHANNEL_ID, f"🪙・usdt: R$ {format_brl(usdt)}")
    update_member_count()

    print("Atualização concluída com sucesso.")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.RequestException as exc:
        print(f"ERRO DE CONEXÃO/API: {exc}", file=sys.stderr)
        raise SystemExit(1)
    except (KeyError, TypeError, ValueError) as exc:
        print(f"ERRO AO LER A RESPOSTA: dados inesperados ({exc}).", file=sys.stderr)
        raise SystemExit(1)
    except Exception as exc:
        print(f"ERRO INESPERADO: {exc}", file=sys.stderr)
        raise
