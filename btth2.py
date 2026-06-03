atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """
    Hiển thị số dư tài khoản và (debug) số tiền mặt trong ATM.
    Không nhận tham số, không trả về giá trị.
    """
    global atm_vault_balance, user_account_balance
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount: int) -> bool:
    """
    Nạp tiền vào tài khoản.
    Tham số:
        amount (int): số tiền muốn nạp, phải > 0
    Giá trị trả về:
        True nếu nạp thành công, False nếu thất bại
    """
    global atm_vault_balance, user_account_balance
    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False

    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True


def check_withdrawal_rules(amount: int) -> str:
    """
    Kiểm tra điều kiện rút tiền.
    Tham số:
        amount (int): số tiền khách muốn rút
    Giá trị trả về:
        "INSUFFICIENT_FUNDS" nếu tài khoản không đủ
        "ATM_OUT_OF_CASH" nếu ATM không đủ tiền mặt
        "INVALID_AMOUNT" nếu số tiền <= 0 hoặc không phải bội số của 50,000
        "OK" nếu hợp lệ
    """
    global atm_vault_balance, user_account_balance
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT"
    if amount % 50000 != 0:
        return "INVALID_AMOUNT"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    return "OK"


def execute_withdrawal(amount: int):
    """
    Thực hiện rút tiền sau khi kiểm tra hợp lệ.
    Tham số:
        amount (int): số tiền khách muốn rút
    """
    global atm_vault_balance, user_account_balance
    fee = 1100
    total_deduction = amount + fee

    user_account_balance -= total_deduction
    atm_vault_balance -= amount

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        choice = input("Vui lòng chọn giao dịch (1-4): ")

        if choice == "1":
            display_balances()

        elif choice == "2":
            try:
                amount = int(input("--- NẠP TIỀN ---\nNhập số tiền muốn nạp: "))
                deposit_money(amount)
            except ValueError:
                print("Số tiền nhập vào phải là số.")

        elif choice == "3":
            try:
                amount = int(input("--- RÚT TIỀN ---\nNhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                if status == "INVALID_AMOUNT":
                    print("Số tiền rút phải là bội số của 50,000 và lớn hơn 0.")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    execute_withdrawal(amount)
            except ValueError:
                print("Số tiền nhập vào phải là số.")

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-4.")


if __name__ == "__main__":
    main()