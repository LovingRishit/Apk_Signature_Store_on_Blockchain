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

# Function to retrieve APK signature from blockchain
def retrieve_apk_signature(hash_value):
    try:
        # Call contract function to retrieve signature based on hash value
        fileName, features, apkType = contract.functions.checkSignature(hash_value).call()
        return fileName, features, apkType
    except Exception as e:
        print(f"Error retrieving APK signature: {e}")
        return None, None, None

# Example: Retrieve and print the stored APK signature
hash_value_to_retrieve = "a488638931b72b2f36cee7a7480029cd2b25c935ec8c2f542ce6f6d602069374"
retrieved_file_name, retrieved_features, retrieved_apk_type = retrieve_apk_signature(hash_value_to_retrieve)
if retrieved_file_name is not None:
    print(f"Retrieved File Name: {retrieved_file_name}")
    print(f"Retrieved Features: {retrieved_features}")
    print(f"Retrieved APK Type: {retrieved_apk_type}")
else:
    print("APK signature not found or error occurred")




