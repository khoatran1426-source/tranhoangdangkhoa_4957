from blockchain import Blockchain

# 1. Khởi tạo chuỗi khối
print("--- Đang khởi tạo Blockchain... ---")
my_blockchain = Blockchain()

# 2. Thêm các giao dịch phát sinh
print("--- Đang thêm các giao dịch mới... ---")
my_blockchain.add_transaction('Alice', 'Bob', 10)
my_blockchain.add_transaction('Bob', 'Charlie', 5)
my_blockchain.add_transaction('Charlie', 'Alice', 3)

# 3. Tiến hành đào khối mới (Proof of Work)
print("--- Đang tính toán đào Khối số 2 (Vui lòng đợi giây lát)... ---")
previous_block = my_blockchain.get_previous_block()
previous_proof = previous_block.proof
new_proof = my_blockchain.proof_of_work(previous_proof)
previous_hash = previous_block.hash

# Thưởng xu cho Miner và đóng gói block mới
my_blockchain.add_transaction('Genesis', 'Miner', 1)
new_block = my_blockchain.create_block(new_proof, previous_hash)
print("--- Đào khối thành công! ---")
print("=" * 50)

# 4. In kết quả chuỗi khối ra màn hình Terminal
for block in my_blockchain.chain:
    print(f"Block #{block.index}")
    print(f"Timestamp: {block.timestamp}")
    print(f"Transactions: {block.transactions}")
    print(f"Proof of Work: {block.proof}")
    print(f"Previous Hash: {block.previous_hash}")
    print(f"Current Hash: {block.hash}")
    print("-" * 50)

# 5. Kiểm tra tính hợp lệ toàn vẹn
valid = my_blockchain.is_chain_valid(my_blockchain.chain)
print(f"KẾT QUẢ KIỂM TRA CHUỖI KHỐI: {valid}")