import os
import sys
import requests

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "").strip()
USD_CHANNEL_ID = os.getenv("USD_CHANNEL_ID", "").strip()
USDT_CHANNEL_ID = os.getenv("USDT_CHANNEL_ID", "").strip()

def stop(message):
    print(f"ERRO: {message}", file=sys.stderr)
    raise SystemExit(1)

if not DISCORD_TOKEN:
    stop("o Secret DISCORD_TOKEN não foi encontrado.")
if not USD_CHANNEL_ID.isdigit():
    stop("o Secret USD_CHANNEL_ID está ausente ou não contém um ID numérico.")
if not USDT_CHANNEL_ID.isdigit():
    stop("o Secret USDT_CHANNEL_ID está ausente ou não contém um ID numérico.")

HEADERS = {
    "Authorization": f"Bot {DISCORD_TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "ProjectStoreRates/1.0"
}

def get_usd_brl():
    print("Buscando cotação USD/BRL...")
    response = requests.get(
        "https://api.frankfurter.dev/v1/latest",
        params={"base": "USD", "symbols": "BRL"},
        timeout=25
    )
    response.raise_for_status()
    value = response.json()["rates"]["BRL"]
    return float(value)

def get_usdt_brl():
    print("Buscando cotação USDT/BRL...")
    response = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "tether", "vs_currencies": "brl"},
        timeout=25
    )
    response.raise_for_status()
    value = response.json()["tether"]["brl"]
    return float(value)

def format_brl(value):
    return f"{value:.2f}".replace(".", ",")

def update_channel(channel_id, new_name):
    url = f"https://discord.com/api/v10/channels/{channel_id}"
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

def main():
    usd = get_usd_brl()
    usdt = get_usdt_brl()

    print(f"USD/BRL: R$ {format_brl(usd)}")
    print(f"USDT/BRL: R$ {format_brl(usdt)}")

    update_channel(USD_CHANNEL_ID, f"💵・usd: R$ {format_brl(usd)}")
    update_channel(USDT_CHANNEL_ID, f"🪙・usdt: R$ {format_brl(usdt)}")

    print("Atualização concluída com sucesso.")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.RequestException as exc:
        print(f"ERRO DE CONEXÃO/API: {exc}", file=sys.stderr)
        raise SystemExit(1)
    except (KeyError, TypeError, ValueError) as exc:
        print(f"ERRO AO LER A COTAÇÃO: resposta inesperada da API ({exc}).", file=sys.stderr)
        raise SystemExit(1)
    except Exception as exc:
        print(f"ERRO INESPERADO: {exc}", file=sys.stderr)
        raise
