import os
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

# Path to the folder containing APK signature JSON files
folder_path = '/home/rishit/Desktop/SIgnatureWorkJul4/signatures1'

# Function to read APK signature JSON files from a folder
def read_apk_signatures_from_folder(folder_path):
    apk_signatures = []
    for filename in os.listdir(folder_path):
        if filename.endswith('.json'):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, 'r') as file:
                apk_signature = json.load(file)
                apk_signatures.append(apk_signature)
    return apk_signatures

# Example function to store a single signature
def store_signature(apk_signature):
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
    print(f"Stored signature for {apk_signature['file_name']}. Transaction receipt: {tx_receipt}")

# Read APK signatures from the folder
apk_signatures = read_apk_signatures_from_folder(folder_path)

# Store each APK signature
for apk_signature in apk_signatures:
    store_signature(apk_signature)




