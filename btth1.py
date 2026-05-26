# Biến lưu trữ dữ liệu video
username = ""
title = ""
description = ""
hashtags = []

while True:
    print("\n--- HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK ---")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-5): ")

    # Bẫy 4: Kiểm tra nhập liệu không phải là số
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    
    status = int(choice)

    if status == 1:
        # Nhập liệu
        raw_user = input("Nhập tên tài khoản: ")
        raw_title = input("Nhập tiêu đề: ")
        raw_desc = input("Nhập mô tả: ")
        raw_tags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        # Bẫy 1 & 2: Kiểm tra dữ liệu rỗng
        if not raw_user.strip():
            print("Tên tài khoản không được rỗng")
        elif not raw_desc.strip():
            print("Mô tả video không được rỗng")
        else:
            username = raw_user.strip()
            title = raw_title.strip().title()
            description = raw_desc.strip()
            hashtags = [tag.strip() for tag in raw_tags.split(",") if tag.strip()]

            print("\n--- BÁO CÁO THỐNG KÊ ---")
            print(f"Tên tài khoản: {username}")
            print(f"Tiêu đề: {title}")
            print(f"Mô tả: {description}")
            print(f"Độ dài mô tả: {len(description)} ký tự")
            print(f"Số lượng từ trong mô tả: {len(description.split())}")
            print(f"Danh sách hashtag: {hashtags}")
            print(f"Số lượng hashtag: {len(hashtags)}")
            print(f"Mô tả (thường): {description.lower()}")
            print(f"Mô tả (hoa): {description.upper()}")

    elif status == 2:
        if not username:
            print("Vui lòng nhập dữ liệu ở chức năng 1 trước!")
        else:
            normalized_user = "@" + username.lower().replace(" ", " ")
            print(f"Tên tài khoản ban đầu: {username}")
            print(f"Tên tài khoản chuẩn hóa: {normalized_user}")

    elif status == 3:
        new_tag = input("Nhập hashtag cần kiểm tra: ").strip()
        # Quy tắc kiểm tra hashtag
        if not new_tag:
            print("Hashtag không được rỗng")
        elif not new_tag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in new_tag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(new_tag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")
        elif not new_tag[1:].isalnum() and "_" not in new_tag:
            print("Hashtag chỉ sử dụng chữ cái, số hoặc dấu gạch dưới")
        else:
            print("Hashtag hợp lệ")
            hashtags.append(new_tag)

    elif status == 4:
        if not description:
            print("Vui lòng nhập dữ liệu ở chức năng 1 trước!")
        else:
            find_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")
            if find_word in description:
                count = description.count(find_word)
                description = description.replace(find_word, replace_word)
                print(f"Mô tả sau khi thay thế: {description}")
                print(f"Số lần xuất hiện: {count}")
            else:
                print("Không tìm thấy từ khóa cần tìm.")

    elif status == 5:
        print("Thoát chương trình")
        break
        
    else:
        # Bẫy 3: Lựa chọn ngoài khoảng 1-5
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")