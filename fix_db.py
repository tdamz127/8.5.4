import sqlite3
import os

DB_PATH = 'auto_ads_cache.db'

def fix_db():
    print(f"[*] Đang kiểm tra và cập nhật database: {DB_PATH}")
    
    # Tìm file đệ quy nếu nó lỡ nằm trong thư mục con
    actual_path = None
    for root, dirs, files in os.walk('.'):
        if DB_PATH in files:
            actual_path = os.path.join(root, DB_PATH)
            break
            
    if not actual_path:
        # Nếu chưa có, cứ tạo mới ở thư mục hiện tại luôn cũng được vì sqlite3 sẽ tự tạo
        actual_path = DB_PATH
        
    print(f"[*] Đã tìm thấy database tại: {actual_path}")
    
    conn = sqlite3.connect(actual_path)
    cursor = conn.cursor()

    # Tạo bảng nếu chưa có (đề phòng)
    try: 
        conn.execute("CREATE TABLE IF NOT EXISTS assigned_orders (order_id TEXT PRIMARY KEY, fiat TEXT, fiat_amt TEXT, token_amt TEXT, group_name TEXT, created_at REAL)")
    except: pass

    try:
        # Cột lưu ID của Đơn Bán (Y) ghép cặp với Đơn Mua (X)
        cursor.execute("ALTER TABLE assigned_orders ADD COLUMN matched_sell_order_id TEXT DEFAULT ''")
        print("[+] Đã thêm cột 'matched_sell_order_id'")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e).lower() or "already exists" in str(e).lower() or "tồn tại" in str(e).lower():
            print("[!] Cột 'matched_sell_order_id' đã tồn tại.")
        else:
            print(f"[-] Lỗi: {e}")

    try:
        # Cột lưu Trạng thái của Đơn Bán (Y)
        cursor.execute("ALTER TABLE assigned_orders ADD COLUMN matched_sell_order_status TEXT DEFAULT ''")
        print("[+] Đã thêm cột 'matched_sell_order_status'")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e).lower() or "already exists" in str(e).lower() or "tồn tại" in str(e).lower():
            print("[!] Cột 'matched_sell_order_status' đã tồn tại.")
        else:
            print(f"[-] Lỗi: {e}")

    conn.commit()
    conn.close()
    print("[*] Cập nhật Database hoàn tất!")

if __name__ == '__main__':
    fix_db()