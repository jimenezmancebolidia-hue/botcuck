import asyncio
from web3 import Web3
from telegram.ext import Application

RPC = "https://rpc-pepu-v2-mainnet-0.t.conduit.xyz"
CONTRACT = "0x2916EDdDEE65F859025C4F44Ac886e065FA47cE2"
GROUP_ID  = "-1008356828222"
BOT_TOKEN = "8665971848:AAEnbUsY7GBQTAoyiKVBrr-qsz0aZ7F4zV0"

# 1. MODIFICACIÓN: Inicialización de la aplicación de Telegram
app = Application.builder().token(BOT_TOKEN).build()

ABI = [{"anonymous":False,"inputs":[
  {"indexed":True,"name":"wallet","type":"address"},
  {"indexed":False,"name":"amountSold","type":"uint256"},
  {"indexed":False,"name":"timestamp","type":"uint256"}
],"name":"CuckoldConfirmed","type":"event"}]

w3 = Web3(Web3.HTTPProvider("https://rpc-pepu-v2-mainnet-0.t.conduit.xyz"))
tkn = w3.eth.contract(address=CONTRACT, abi=ABI)

async def handle_event(event):
    wallet = event['args']['wallet']
    amount = event['args']['amountSold'] / 1e18
    short  = wallet[:6] + "..." + wallet[-4:]
    msg = (
        f"🔴 *NUEVO CUCKOLD CONFIRMADO* 🐔\n\n"
        f"Wallet: `{short}`\n"
        f"Vendió: {amount:,.0f} $CUCK\n\n"
        f"[Ver en pepuscan](https://pepuscan.com/address/{wallet})"
    )
    await app.bot.send_message(GROUP_ID, msg, parse_mode="Markdown")

# 2. MODIFICACIÓN: Bucle asíncrono para que el bot no se cierre
async def main():
    print("Vigilando el Muro de la Vergüenza...")
    # Crear un filtro de eventos
    event_filter = tkn.events.CuckoldConfirmed.create_filter(from_block='latest')
    while True:
        for event in event_filter.get_new_entries():
            await handle_event(event)
        await asyncio.sleep(300) # Revisa cada 300 segundos

if __name__ == "__main__":
    asyncio.run(main())