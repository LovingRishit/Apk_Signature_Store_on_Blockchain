import json
from web3 import Web3

# Connect to an Ethereum node (e.g., Ganache, Infura, local node)
w3 = Web3(Web3.HTTPProvider('http://127.0.0.1:8545'))

# Load contract ABI
with open('/home/rishit/apk_signature_store/build/contracts/ApkSignatureStore.json') as f:
    contract_abi = json.load(f)['abi']

# Contract address on the Ethereum network
contract_address = '0x8528767917eC3Ea0A7A7fe57C73b7835D7439ea1'

# Set up contract instance
contract = w3.eth.contract(address=contract_address, abi=contract_abi)

# Example APK signature data
apk_signature = {
    "file_name": "000cc3026c6f458a8d57e0df258a1249.apk",
    "hash_value": "a488638931b72b2f36cee7a7480029cd2b25c935ec8c2f542ce6f6d602069374",
    "features": {
      "MOUNT_UNMOUNT_FILESYSTEMS": 1,
      "ACCESS_NETWORK_STATE": 0,
      "GET_TASKS": 1,
      "SEND_SMS.1": 1,
      "WRITE_SMS": 0,
      "CHANGE_NETWORK_STATE": 1,
      "CHANGE_CONFIGURATION": 0,
      "RECEIVE_SMS": 0,
      "READ_SMS.1": 0,
      "READ_SETTINGS": 0,
      "CHANGE_WIFI_STATE.1": 1,
      "ACCESS_LOCATION_EXTRA_COMMANDS": 0,
      "getInputStream": 1,
      "getOutputStream": 1,
      "startService": 1,
      "INTERNET.1": 0,
      "UPDATE_APP_OPS_STATS.1": 0,
      "INTERNET": 1,
      "ACCESS_MTK_MMHW": 0,
      "RECEIVE_WAP_PUSH": 0,
      "WRITE_SETTINGS": 0,
      "ACCESS_NETWORK_STATE.1": 1,
      "ACCESS_CACHE_FILESYSTEM": 0,
      "WRITE_APN_SETTINGS": 0,
      "READ_INTERNAL_STORAGE": 0,
      "RECEIVE_MMS.1": 0,
      "INTERACT_ACROSS_USERS_FULL.1": 0,
      "SAMSUNG_TUNTAP": 0,
      "READ_PHONE_STATE": 1,
      "READ_USER_DICTIONARY.1": 0,
      "WRITE_SECURE_SETTINGS": 0,
      "getLastKnownLocation": 1,
      "WRITE_INTERNAL_STORAGE": 0,
      "BROADCAST_STICKY.1": 0,
      "isProviderEnabled": 1,
      "DISABLE_KEYGUARD": 1,
      "CALL_PHONE.1": 0,
      "ACCESS_COARSE_LOCATION.1": 0,
      "SYSTEM_ALERT_WINDOW.1": 0,
      "getDeviceId": 1,
      "READ_EXTERNAL_STORAGE": 0,
      "getSubscriberId": 1,
      "ACCESS_WIFI_STATE.1": 1,
      "ACCESS_FINE_LOCATION": 0,
      "getClassLoader": 1,
      "getMethod": 1,
      "RUN_INSTRUMENTATION": 0
    },
    "Type": "Riskware"
  }


# Convert features to JSON string
features_str = json.dumps(apk_signature['features'])

# Your Ethereum account and private key (for sending transactions)
account = w3.eth.accounts[0]
private_key = '3456ffb989be59c4840f7abf062a736f4165d78f9850e5c5f236ff38f8ffec96'

# Encode function call
nonce = w3.eth.get_transaction_count(account)
tx = contract.functions.storeSignature(
    apk_signature['file_name'],
    apk_signature['hash_value'],
    features_str,
    apk_signature['Type']
).build_transaction({
    'from': account,
    'gas': 2000000,
    'gasPrice': w3.to_wei('50', 'gwei'),
    'nonce': nonce,
})

# Sign the transaction
signed_tx = w3.eth.account.sign_transaction(tx, private_key=private_key)

# Send the transaction
tx_hash = w3.eth.send_raw_transaction(signed_tx.rawTransaction)

# Wait for transaction receipt
tx_receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
print(f"Transaction receipt: {tx_receipt}")

# Check if the signature is stored (optional)
fileName, features, apkType = contract.functions.checkSignature(apk_signature['hash_value']).call()
print(f"File Name: {fileName}")
print(f"Features: {features}")
print(f"APK Type: {apkType}")




