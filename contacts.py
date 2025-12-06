phonebook = [] 

def show_menu():
    print("\n===== QUẢN LÝ DANH BẠ =====")
    print("1. Thêm liên hệ mới")
    print("2. Xem danh sách liên hệ (Sẽ phát triển sau)")
    print("3. Thoát")

def add_contact(name, phone):
    """Thêm một liên hệ mới vào phonebook dưới dạng dictionary."""
    new_contact = {
        'name': name,
        'phone': phone
    }
    # Lưu vào danh sách toàn cục phonebook
    phonebook.append(new_contact) 
    print(f"✅ Đã thêm liên hệ: {name} - {phone}")

def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            print("\n--- THÊM LIÊN HỆ MỚI ---")
            name = input("Nhập Tên: ").strip()
            phone = input("Nhập Số điện thoại: ").strip()
            # Gọi hàm thêm liên hệ
            add_contact(name, phone) 
        elif choice == '3':
            print("Tạm biệt! Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    main()