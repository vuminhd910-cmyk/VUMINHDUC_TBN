class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = account_name.strip().upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        new_name = value.strip()
        if not new_name:
            print("Tên tài khoản không được để trống")
            return
        self._account_name = new_name.upper()
        print(f"Cập nhật thành công. Tên mới: {self._account_name}")

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            return
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return
        total_deduction = amount + self.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
            return
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND\nPhí giao dịch: {self.transaction_fee:,} VND")

    def display_info(self):
        print(f"--- THÔNG TIN TÀI KHOẢN ---\nNgân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}\nTên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,} VND\nPhí giao dịch: {self.transaction_fee:,} VND")

def main():
    current_account = None
    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("""
                1. Mở tài khoản mới
                2. Xem thông tin tài khoản
                3. Giao dịch Nạp / Rút tiền
                4. Cập nhật Tên chủ tài khoản
                5. Đổi phí giao dịch hệ thống
                6. Thoát chương trình
                ==========================================
                Chọn chức năng (1-6): 
            """)
        
        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case '1':
                acc_num = input("Nhập số tài khoản 10 chữ số: ")
                if BankAccount.validate_account_number(acc_num):
                    name = input("Nhập tên chủ tài khoản: ")
                    current_account = BankAccount(acc_num, name)
                    print("Mở tài khoản thành công!")
                else:
                    print("Số tài khoản không hợp lệ! Số tài khoản phải gồm đúng 10 chữ số.")

            case '2':
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()

            case '3':
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    sub_choice = input("1. Nạp tiền\n2. Rút tiền\nChọn loại giao dịch (1-2): ")
                    try:
                        amount = int(input("Nhập số tiền giao dịch: "))
                        if sub_choice == '1':
                            current_account.deposit(amount)
                        elif sub_choice == '2':
                            current_account.withdraw(amount)
                        print(f"Số dư mới: {current_account.balance:,} VND")
                    except ValueError:
                        print("Vui lòng nhập số tiền hợp lệ.")

            case '4':
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    new_name = input("Nhập tên mới: ")
                    current_account.account_name = new_name

            case '5':
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
                try:
                    new_fee = int(input("Nhập phí giao dịch mới: "))
                    BankAccount.update_transaction_fee(new_fee)
                except ValueError:
                    print("Phí không hợp lệ.")

            case '6':
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-6.") 

if __name__ == "__main__":
    main() 