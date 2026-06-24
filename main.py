def get_valid_string(prompt, error_msg="Lỗi: Dữ liệu không được để trống. Vui lòng nhập lại!"):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(error_msg)

def get_valid_number(prompt, min_value=0, max_value=None, is_int=False, error_msg="Lỗi: Vui lòng nhập số hợp lệ!"):
    while True:
        try:
            val_str = input(prompt).strip()
            value = int(val_str) if is_int else float(val_str)
            
            if value < min_value:
                print(f"Lỗi: Giá trị không được nhỏ hơn {min_value}!")
                continue
            if max_value is not None and value > max_value:
                print(f"Lỗi: Giá trị không được lớn hơn {max_value}!")
                continue
            return value
        except ValueError:
            print(error_msg)
class InventoryItem:
    def __init__(self, item_id, name, category, quantity, unit_price, storage_fee):
        self.id = item_id
        self.name = name
        self.category = category
        self.quantity = quantity
        self.unit_price = unit_price
        self.storage_fee = storage_fee
        self.total_inventory_value = 0.0
        self.inventory_type = ""
        self.calculate_inventory_value()
        self.classify_inventory()

    def calculate_inventory_value(self):
        self.total_inventory_value = (self.quantity * self.unit_price) + self.storage_fee

    def classify_inventory(self):
        if self.total_inventory_value < 5000000:
            self.inventory_type = "Thấp"
        elif 5000000 <= self.total_inventory_value < 20000000:
            self.inventory_type = "Trung bình"
        elif 20000000 <= self.total_inventory_value <= 50000000:
            self.inventory_type = "Cao"
        else:
            self.inventory_type = "Rất cao"
class InventoryManager:
    def __init__(self):
        self.items = []

    def _find_by_id(self, target_id):
        for item in self.items:
            if item.id == target_id:
                return item
        return None

    def add_item(self):
        print("\n--- THÊM HÀNG HÓA MỚI ---")
        while True:
            item_id = get_valid_string("Nhập mã hàng hóa: ")
            if self._find_by_id(item_id):
                print("Lỗi: Mã hàng hóa này đã tồn tại! Vui lòng nhập mã khác.")
            else:
                break
                
        name = get_valid_string("Nhập tên hàng hóa: ")
        category = get_valid_string("Nhập danh mục hàng hóa: ")
        quantity = get_valid_number("Nhập số lượng tồn kho (0 -> 100000): ", min_value=0, max_value=100000, is_int=True)
        unit_price = get_valid_number("Nhập đơn giá (>= 0): ", min_value=0)
        storage_fee = get_valid_number("Nhập chi phí lưu kho (>= 0): ", min_value=0)

        new_item = InventoryItem(item_id, name, category, quantity, unit_price, storage_fee)
        self.items.append(new_item)
        print(" Thêm hàng hóa thành công!")

    def show_all(self):
        if not self.items:
            print("\nKho hàng trống hiện tại không có sản phẩm nào.")
            return
        
        print("\n" + "="*115)
        print(f"{'Mã':<10} | {'Tên sản phẩm':<20} | {'Danh mục':<15} | {'SL':<8} | {'Đơn giá':<12} | {'Phí lưu kho':<12} | {'Tổng giá trị':<15} | {'Phân loại':<10}")
        print("="*115)
        for item in self.items:
            print(f"{item.id:<10} | {item.name:<20} | {item.category:<15} | {item.quantity:<8} | {item.unit_price:<12,.0f} | {item.storage_fee:<12,.0f} | {item.total_inventory_value:<15,.0f} | {item.inventory_type:<10}")
        print("="*115)

    def update_item(self):
        print("\n--- CẬP NHẬT THÔNG TIN HÀNG HÓA ---")
        target_id = get_valid_string("Nhập mã hàng hóa cần cập nhật: ")
        item = self._find_by_id(target_id)
        
        if not item:
            print("Lỗi: Không tìm thấy mã hàng hóa này trong hệ thống!")
            return

        print(f"Đang cập nhật cho sản phẩm: {item.name}")
        item.quantity = get_valid_number("Nhập số lượng mới (0 -> 100000): ", min_value=0, max_value=100000, is_int=True)
        item.unit_price = get_valid_number("Nhập đơn giá mới: ", min_value=0)
        item.storage_fee = get_valid_number("Nhập chi phí lưu kho mới: ", min_value=0)
    
        item.calculate_inventory_value()
        item.classify_inventory()
        print(" Cập nhật thông tin thành công!")

    def delete_item(self):
        print("\n--- XÓA HÀNG HÓA ---")
        target_id = get_valid_string("Nhập mã hàng hóa cần xóa: ")
        item = self._find_by_id(target_id)
        
        if not item:
            print("Lỗi: Không tìm thấy mã hàng hóa này trong hệ thống!")
            return

        confirm = get_valid_string(f"Bạn có chắc chắn muốn xóa sản phẩm '{item.name}' không? (y/n): ").lower()
        if confirm == 'y':
            self.items.remove(item)
            print(" Xóa hàng hóa thành công!")
        else:
            print(" Đã hủy thao tác xóa.")

    def search_item(self):
        print("\n--- TÌM KIẾM HÀNG HÓA ---")
        target_id = get_valid_string("Nhập mã hàng hóa cần tìm: ")
        item = self._find_by_id(target_id)
        
        if not item:
            print("Không tìm thấy hàng hóa phù hợp.")
            return
            
        print("\n--- THÔNG TIN SẢN PHẨM TÌM THẤY ---")
        print(f"Mã sản phẩm: {item.id}")
        print(f"Tên sản phẩm: {item.name}")
        print(f"Danh mục: {item.category}")
        print(f"Số lượng: {item.quantity}")
        print(f"Đơn giá: {item.unit_price:,.0f} VND")
        print(f"Chi phí lưu kho: {item.storage_fee:,.0f} VND")
        print(f"Tổng giá trị tồn kho: {item.total_inventory_value:,.0f} VND")
        print(f"Phân loại tồn kho: {item.inventory_type}")
def main():
    manager = InventoryManager()
    
    while True:
        print("\n" + "="*30 + " MENU " + "="*30)
        print("1. Hiển thị danh sách hàng hóa")
        print("2. Thêm hàng hóa mới")
        print("3. Cập nhật thông tin hàng hóa")
        print("4. Xóa hàng hóa")
        print("5. Tìm kiếm hàng hóa")
        print("6. Thoát chương trình")
        print("="*66)
        
        choice = get_valid_string("Nhập lựa chọn của bạn (1-6): ")
        
        if choice == '1':
            manager.show_all()
        elif choice == '2':
            manager.add_item()
        elif choice == '3':
            manager.update_item()
        elif choice == '4':
            manager.delete_item()
        elif choice == '5':
            manager.search_item()
        elif choice == '6':
            print("\nCám ơn bạn đã sử dụng chương trình quản lý kho hàng!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()