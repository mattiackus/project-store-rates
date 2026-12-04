import os
import sys
import requests

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
USD_CHANNEL_ID = os.getenv("USD_CHANNEL_ID")
USDT_CHANNEL_ID = os.getenv("USDT_CHANNEL_ID")

if not all([DISCORD_TOKEN, USD_CHANNEL_ID, USDT_CHANNEL_ID]):
    raise SystemExit("ERRO: configure DISCORD_TOKEN, USD_CHANNEL_ID e USDT_CHANNEL_ID nos Secrets.")

HEADERS = {
    "Authorization": f"Bot {DISCORD_TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "ProjectStoreRates/1.0"
}

def get_usd_brl():
    response = requests.get(
        "https://api.frankfurter.dev/v1/latest",
        params={"base": "USD", "symbols": "BRL"},
        timeout=20
    )
    response.raise_for_status()
    return float(response.json()["rates"]["BRL"])

def get_usdt_brl():
    response = requests.get(
        "https://api.coingecko.com/api/v3/simple/price",
        params={"ids": "tether", "vs_currencies": "brl"},
        timeout=20
    )
    response.raise_for_status()
    return float(response.json()["tether"]["brl"])

def update_channel(channel_id, new_name):
    url = f"https://discord.com/api/v10/channels/{channel_id}"

    # Evita fazer uma alteração desnecessária caso o nome já esteja correto.
    current = requests.get(url, headers=HEADERS, timeout=20)
    current.raise_for_status()
    if current.json().get("name") == new_name:
        print(f"Sem alteração: {new_name}")
        return

    response = requests.patch(
        url,
        headers=HEADERS,
        json={"name": new_name},
        timeout=20
    )
    if not response.ok:
        raise RuntimeError(
            f"Discord retornou HTTP {response.status_code}: {response.text[:500]}"
        )
    print(f"Canal atualizado: {new_name}")

def main():
    usd = get_usd_brl()
    usdt = get_usdt_brl()

    usd_name = f"💵・usd: R$ {usd:.2f}".replace(".", ",")
    usdt_name = f"🪙・usdt: R$ {usdt:.2f}".replace(".", ",")

    update_channel(USD_CHANNEL_ID, usd_name)
    update_channel(USDT_CHANNEL_ID, usdt_name)
    print("Atualização concluída.")

if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Falha na atualização: {exc}", file=sys.stderr)
        raise
