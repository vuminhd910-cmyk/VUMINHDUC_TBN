class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        """Ẩn mật khẩu khi truy cập."""
        return "********"

    @password.setter
    def password(self, value):
        if len(value) < 6:
            raise ValueError("Mật khẩu quá ngắn")
        self.__password = value

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """Thay đổi giới hạn profile cho toàn hệ thống."""
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}")

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
        else:
            self.profiles.append(profile_name)
            print(f"Đã thêm profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Gói cước đã nâng cấp thành công lên {new_plan}")
        else:
            print("Gói cước không hợp lệ!")

    def display_info(self):
        print(f"\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Email: {self.email}\nMật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}\nProfiles: {', '.join(self.profiles) if self.profiles else 'Chưa có'}")

# --- Hệ thống Menu CLI ---
def main():
    current_account = None
    
    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("""
                1. Đăng ký tài khoản mới
                2. Xem thông tin tài khoản
                3. Thêm người xem
                4. Nâng cấp gói cước
                5. Cập nhật chính sách Netflix
                6. Thoát chương trình
                ===================================
                Chọn chức năng (1-6): 
         """)
        choice = input("Chọn chức năng (1-6): ")

        match choice:
            case '1':
                email = input("Nhập Email: ")
                if not NetflixAccount.validate_email(email):
                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                    continue
                
                pwd = input("Nhập mật khẩu (tối thiểu 6 ký tự): ")
                try:
                    current_account = NetflixAccount(email)
                    current_account.password = pwd
                    print("Đăng ký thành công!")
                except ValueError as e:
                    print(f"Lỗi: {e}")

            case '2':
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    current_account.display_info()

            case '3':
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    name = input("Nhập tên profile mới: ")
                    current_account.add_profile(name)

            case '4':
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    plan = input("Chọn gói (Basic/Standard/Premium): ")
                    current_account.upgrade_plan(plan)

            case '5':
                try:
                    new_limit = int(input("Nhập giới hạn profile mới: "))
                    NetflixAccount.update_max_profiles(new_limit)
                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ.")

            case '6':
                print("Chào tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1-6.") 
           

if __name__ == "__main__":
    main() 