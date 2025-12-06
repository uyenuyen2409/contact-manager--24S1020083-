# ... (giữ nguyên phonebook, add_contact)

def show_menu():
    """Hiển thị menu chức năng cơ bản (Cập nhật cho Bước 5)."""
    print("\n===== QUẢN LÝ DANH BẠ =====")
    print("1. Thêm liên hệ mới")
    print("2. Xem danh sách liên hệ")
    print("3. Tìm kiếm liên hệ") # Thêm lựa chọn 3
    print("4. Thoát") # Thay 3 thành 4

# Thêm hàm tìm kiếm
def search_contact(search_name):
    """Tìm kiếm liên hệ theo tên (không phân biệt chữ hoa/chữ thường)."""
    print(f"\n--- KẾT QUẢ TÌM KIẾM cho '{search_name}' ---")
    
    found = False
    # Duyệt qua từng liên hệ trong danh bạ
    for contact in phonebook:
        # So sánh tên (chuyển sang chữ thường để tìm kiếm không phân biệt hoa/thường)
        if search_name.lower() in contact['name'].lower():
            print(f"✅ Tên: {contact['name']} - SĐT: {contact['phone']}")
            found = True
            
    if not found:
        print(f"❌ Không tìm thấy liên hệ nào có tên gần giống '{search_name}'.")

# Cập nhật hàm main()
def main():
    """Hàm chính của chương trình."""
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            # Code Thêm liên hệ
            print("\n--- THÊM LIÊN HỆ MỚI ---")
            name = input("Nhập Tên: ").strip()
            phone = input("Nhập Số điện thoại: ").strip()
            add_contact(name, phone) 
        elif choice == '2':
            # Code Xem danh sách liên hệ (từ Bước 4)
            view_contacts()
        elif choice == '3': # Xử lý lựa chọn Tìm kiếm
            search_name = input("Nhập tên người cần tìm: ").strip()
            search_contact(search_name)
        elif choice == '4': # Xử lý lựa chọn Thoát
            print("Tạm biệt! Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    main()