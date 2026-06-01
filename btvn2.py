saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Vui lòng chọn chức năng (1-7): ").strip()

    match choice:
        case "1":
            print("Danh sách sổ tiết kiệm:")
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống.")
            else:
                for index, account in enumerate(saving_accounts, start=1):
                    print(f"{index}. ID: {account['account_id']}, Khách hàng: {account['customer_name']}, Số dư: {account['balance']} VND, Kỳ hạn: {account['term_months']} tháng, Lãi suất: {account['interest_rate']}%, Trạng thái: {account['status']}")

        case "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            
            if any(acc["account_id"] == account_id for acc in saving_accounts):
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
                
            customer_name = input("Nhập tên khách hàng: ").strip()
            if not customer_name:
                print("Tên khách hàng không được để trống!")
                continue
                
            deposit_money = input("Nhập số tiền gửi: ").strip()
            term_money = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            
            if not deposit_money.isdigit() or int(deposit_money) <= 0:
                print("Số tiền gửi không hợp lệ!")
                continue

            if not term_money.isdigit() or int(term_money) <= 0:
                print("Kỳ hạn gửi không hợp lệ!")
                continue
                
            annual_interest_rate = input("Nhập lãi suất năm: ").strip()
            interest_rate = float(annual_interest_rate)
            if interest_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue
                
            # Thêm đối tượng mới vào hệ thống dữ liệu
            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": int(deposit_money),
                "term_months": int(term_money),
                "interest_rate": interest_rate,
                "status": "active"
            }
            saving_accounts.append(new_account)
            print("Mở sổ tiết kiệm mới thành công!")
            
        case "3":
            target_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            
            acc = None
            for a in saving_accounts:
                if a["account_id"] == target_id:
                    acc = a
                    break

            if acc is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if acc["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
                
            new_name = input("Nhập tên khách hàng mới: ").strip()
            if not new_name:
                print("Tên khách hàng không được để trống!")
                continue
                
            deposit_money = input("Nhập số tiền gửi mới: ").strip()
            term_money = input("Nhập kỳ hạn mới theo tháng: ").strip()
            if not deposit_money.isdigit() or not term_money.isdigit() or int(deposit_money) <= 0 or int(term_money) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ!")
                continue
                
            annual_interest_rate = input("Nhập lãi suất năm mới: ").strip()
            try:
                new_rate = float(annual_interest_rate)
                if new_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    continue
            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue
                
            acc["customer_name"] = new_name
            acc["balance"] = int(deposit_money)
            acc["term_months"] = int(term_money)
            acc["interest_rate"] = new_rate
            print("Cập nhật thông tin sổ tiết kiệm thành công.")
            
        case "4":
            print("\n--- TẤT TOÁN SỔ TIẾT KIỆM ---")
            target_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            
            acc = next((a for a in saving_accounts if a["account_id"] == target_id), None)
            if acc is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if acc["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue
                
            acc["status"] = "closed"
            print(f"Tất toán sổ tiết kiệm {target_id} thành công!")
            
        case "5":
            target_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            
            acc = None
            for a in saving_accounts:
                if a["account_id"] == target_id:
                    acc = a
                    break

            if acc is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if acc["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                continue
                
            interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
            total_receive = acc["balance"] + interest
            
            print(f"==== BẢNG TÍNH LÃI ĐÚNG HẠN SỔ {target_id} ====")
            print(f"- Tiền gửi: {acc['balance']} VNĐ")
            print(f"- Lãi suất: {acc['interest_rate']}%/năm")
            print(f"- Tiền lãi: {int(interest)} VNĐ")
            print(f"- Tổng tiền nhận khi đến hạn: {int(total_receive)} VNĐ")
            
        case "6":
            target_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            
            acc = None
            for a in saving_accounts:
                if a["account_id"] == target_id:
                    acc = a
                    break

            if acc is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue
                
            if acc["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                continue
                
            actual_months_str = input("Nhập số tháng thực gửi: ").strip()
            if not actual_months_str.isdigit() or int(actual_months_str) <= 0:
                print("Số tháng thực gửi phải là số nguyên dương.")
                continue
                
            actual_months = int(actual_months_str)
            
            if actual_months < acc["term_months"]:
                applied_rate = 0.5
                type_text = "RÚT TRƯỚC HẠN (Hưởng lãi không kỳ hạn)"
            else:
                applied_rate = acc["interest_rate"]
                type_text = "RÚT ĐÚNG HẠN / ĐỦ KỲ HẠN"
                
            actual_interest = acc["balance"] * applied_rate / 100 * actual_months / 12
            actual_total = acc["balance"] + actual_interest
            
            print(f"- Loại hình tất toán: {type_text}")
            print(f"- Lãi suất áp dụng: {applied_rate}%/năm")
            print(f"- Số tháng thực tế tính lãi: {actual_months} tháng")
            print(f"- Tiền lãi thực nhận: {int(actual_interest)} VNĐ")
            print(f"=> TỔNG TIỀN THỰC NHẬN: {int(actual_total)} VNĐ")
            
        case "7":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")