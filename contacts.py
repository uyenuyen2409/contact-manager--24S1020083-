# ... (giữ nguyên phonebook, add_contact, show_menu)

def view_contacts():
    """Duyệt danh sách và in ra toàn bộ tên kèm số điện thoại đã lưu."""
    print("\n===== DANH SÁCH LIÊN HỆ =====")
    if not phonebook:
        print("Danh bạ trống. Vui lòng thêm liên hệ mới.")
        return

    for i, contact in enumerate(phonebook):
        # In ra danh sách theo định dạng
        print(f"{i+1}. Tên: {contact['name']} - SĐT: {contact['phone']}")
    
def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            # Code Thêm liên hệ (đã có từ Bước 3)
            print("\n--- THÊM LIÊN HỆ MỚI ---")
            name = input("Nhập Tên: ").strip()
            phone = input("Nhập Số điện thoại: ").strip()
            add_contact(name, phone) 
        elif choice == '2': # Lựa chọn mới cho Bước 4
            view_contacts()
        elif choice == '3':
            print("Tạm biệt! Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            
# ... (giữ nguyên if __name__ == "__main__": main())
# ... (giữ nguyên phonebook, add_contact, show_menu)

def view_contacts():
    """Duyệt danh sách và in ra toàn bộ tên kèm số điện thoại đã lưu."""
    print("\n===== DANH SÁCH LIÊN HỆ =====")
    if not phonebook:
        print("Danh bạ trống. Vui lòng thêm liên hệ mới.")
        return

    for i, contact in enumerate(phonebook):
        # In ra danh sách theo định dạng
        print(f"{i+1}. Tên: {contact['name']} - SĐT: {contact['phone']}")
    
def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            # Code Thêm liên hệ (đã có từ Bước 3)
            print("\n--- THÊM LIÊN HỆ MỚI ---")
            name = input("Nhập Tên: ").strip()
            phone = input("Nhập Số điện thoại: ").strip()
            add_contact(name, phone) 
        elif choice == '2': # Lựa chọn mới cho Bước 4
            view_contacts()
        elif choice == '3':
            print("Tạm biệt! Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")
            
# ... (giữ nguyên if __name__ == "__main__": main())