from binance.client import Client

API_KEY = "MS9Yf2SbA0V0E0259kffu3dOoVUhetAB3FBnbVeIlgh1IVvQJQeNxud7eFJF9ENd"
API_SECRET = "4RNQkrMczHc9fpukhKGBTByg7HiEoVyL1ue4NEPdzF2tM25Za9NV0KbgEgq5Bwrf"

def get_client():
    client = Client(API_KEY, API_SECRET)

    # Binance Futures Testnet endpoint
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client