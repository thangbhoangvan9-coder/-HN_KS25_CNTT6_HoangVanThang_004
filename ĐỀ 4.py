class Order:
    def __init__(self, order_id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.id = order_id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        
        self.total_amount = 0
        self.order_type = ""
        
        self.calculate_total_amount()
        self.classify_order()

    def calculate_total_amount(self):
        total = (self.unit_price * self.quantity) + self.shipping_fee - self.voucher
        if total < 0:
            self.total_amount = 0
        else:
            self.total_amount = total

    def classify_order(self):
        match self.total_amount:
            case amnt if amnt < 500000:
                self.order_type = "Nhỏ"
            case amnt if amnt < 2000000:
                self.order_type = "Trung bình"
            case amnt if amnt < 10000000:
                self.order_type = "Lớn"
            case _:  
                self.order_type = "VIP"


class OrderManager:
    def __init__(self):
        self.orders = []

    def check_id_exists(self, order_id):
        for order in self.orders:
            if order.id.lower() == order_id.lower():
                return True
        return False

    def add_order(self, order):
        self.orders.append(order)
        print("Đã thêm đơn hàng mới vào hệ thống!")

    def show_all(self):
        if len(self.orders) == 0:
            print("Danh sách đơn hàng đang rỗng!")
            return

        print(f"{'Mã ĐH':<10} | {'Tên Khách Hàng':<20} | {'Tên Sản Phẩm':<18} | {'Đơn Giá':<12} | {'SL':<5} | {'Phí Ship':<10} | {'Voucher':<10} | {'Tổng Tiền':<12} | {'Phân Loại'}")
        for o in self.orders:
            print(f"{o.id:<10} | {o.customer_name:<20} | {o.product_name:<18} | {o.unit_price:<12,.0f} | {o.quantity:<5} | {o.shipping_fee:<10,.0f} | {o.voucher:<10,.0f} | {o.total_amount:<12,.0f} | {o.order_type}")
        

    def update_order(self, order_id):
        target_order = None
        for o in self.orders:
            if o.id.lower() == order_id.lower():
                target_order = o
                break
        if target_order is None:
            print("Không tìm thấy đơn hàng cần cập nhật!")
            return

        print(f"\n--- ĐANG CẬP NHẬT ĐƠN HÀNG: {target_order.id} ---")
        target_order.unit_price = get_valid_number("Nhập đơn giá mới: ", float, min_val=0)
        target_order.quantity = get_valid_number("Nhập số lượng mới (1-1000): ", int, min_val=1, max_val=1000)
        target_order.shipping_fee = get_valid_number("Nhập phí vận chuyển mới: ", float, min_val=0)
        target_order.voucher = get_valid_number("Nhập giá trị voucher mới: ", float, min_val=0)
        target_order.calculate_total_amount()
        target_order.classify_order()
        print(" Cập nhật số liệu đơn hàng thành công!")

    def delete_order(self, order_id):
        target_order = None
        for o in self.orders:
            if o.id.lower() == order_id.lower():
                target_order = o
                break
        if target_order is None:
            print("Không tìm thấy đơn hàng cần xóa!")
            return
        confirm = input(f"Bạn có chắc muốn xóa đơn hàng '{order_id}' không? (Y/N): ").strip().lower()
        
      
        match confirm:
            case 'y' | 'yes':
                self.orders.remove(target_order)
                print("Xóa đơn hàng thành công!")
            case 'n' | 'no':
                print("Đã hủy thao tác xóa đơn hàng!")
            case _:
                print("Lựa chọn không hợp lệ, hệ thống tự động hủy thao tác!")

    def search_order(self, keyword):
        keyword = keyword.lower().strip()
        search_results = []

        for o in self.orders:
            if keyword in o.customer_name.lower() or keyword in o.product_name.lower():
                search_results.append(o)
        if len(search_results) == 0:
            print("Không tìm thấy đơn hàng nào phù hợp với từ khóa!")
            return
        print(f"--- KẾT QUẢ TÌM KIẾM CHO TỪ KHÓA '{keyword}' ---")
        print(f"{'Mã ĐH':<10} | {'Tên Khách Hàng':<20} | {'Tên Sản Phẩm':<18} | {'Đơn Giá':<12} | {'SL':<5} | {'Phí Ship':<10} | {'Voucher':<10} | {'Tổng Tiền':<12} | {'Phân Loại'}")

        for o in search_results:
            print(f"{o.id:<10} | {o.customer_name:<20} | {o.product_name:<18} | {o.unit_price:<12,.0f} | {o.quantity:<5} | {o.shipping_fee:<10,.0f} | {o.voucher:<10,.0f} | {o.total_amount:<12,.0f} | {o.order_type}")



def get_non_empty_string(prompt):
    while True:
        value = input(prompt).strip()
        if value != "": 
            return value
        print("Trường này không được để trống! Vui lòng nhập lại.")


def get_valid_number(prompt, number_type, min_val=None, max_val=None):
    while True:
        try:
            user_input = input(prompt)
            value = number_type(user_input)
            if min_val is not None and value < min_val:
                print(f"[LỖI] Giá trị nhập vào phải >= {min_val}!")
                continue
            if max_val is not None and value > max_val:
                print(f"[LỖI] Giá trị nhập vào phải <= {max_val}!")
                continue
            return value
        except ValueError:
            print(f"[LỖI] Sai định dạng! Vui lòng nhập một số.")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Cập nhật đơn hàng")
    print("4. Xóa đơn hàng")
    print("5. Tìm kiếm đơn hàng")
    print("6. Thoát")
    print("=====================================")


def main():
    manager = OrderManager()
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn (1-6): ").strip()

        match choice:
            case '1':
                manager.show_all()
            case '2':
                print("\n--- NHẬP THÔNG TIN ĐƠN HÀNG MỚI ---")
                while True:
                    order_id = get_non_empty_string("Nhập mã đơn hàng: ")
                    if manager.check_id_exists(order_id):
                        print("[LỖI] Mã đơn hàng này đã tồn tại! Vui lòng dùng mã khác.")
                    else:
                        break
                
                customer_name = get_non_empty_string("Nhập tên khách hàng: ")
                product_name = get_non_empty_string("Nhập tên sản phẩm: ")
                unit_price = get_valid_number("Nhập đơn giá sản phẩm: ", float, min_val=0)
                quantity = get_valid_number("Nhập số lượng mua (1-1000): ", int, min_val=1, max_val=1000)
                shipping_fee = get_valid_number("Nhập phí vận chuyển: ", float, min_val=0)
                voucher = get_valid_number("Nhập số tiền giảm giá (Voucher): ", float, min_val=0)

                new_order = Order(order_id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher)
                manager.add_order(new_order)

            case '3':
                order_id = get_non_empty_string("Nhập mã đơn hàng cần cập nhật: ")
                manager.update_order(order_id)
            case '4':
                order_id = get_non_empty_string("Nhập mã đơn hàng cần xóa: ")
                manager.delete_order(order_id)
            case '5':
                keyword = get_non_empty_string("Nhập từ khóa cần tìm (Tên KH hoặc Tên SP): ")
                manager.search_order(keyword)
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý đơn hàng!")
                break 
            case _:  
                print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.")
if __name__ == "__main__":
    main()