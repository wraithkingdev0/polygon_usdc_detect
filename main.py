from web3 import Web3

w3 = Web3(Web3.HTTPProvider("https://polygon-rpc.com"))

tx_hash = "0xbf93412bbe38086717af3e85c76b5cc46e18ce95a2f9c51eb0c87066bce64efa"
usdc_address = "0x3c499c542cef5e3811e1192ce70d8cc03d5c3359"
polygon_decimals = 1_000_000

receipt = w3.eth.get_transaction_receipt(tx_hash)
USDC = Web3.to_checksum_address(usdc_address)
TRANSFER_SIG = Web3.keccak(text="Transfer(address,address,uint256)")

for log in receipt.logs:
    if log.address.lower() == USDC.lower() and log.topics[0] == TRANSFER_SIG:
        to_addr = Web3.to_checksum_address(log.topics[2][-20:].hex())
        raw_amount = int.from_bytes(log.data, "big")
        amount_usdc = raw_amount / polygon_decimals

        print("To:", to_addr)
        print("Amount USDC:", amount_usdc)
