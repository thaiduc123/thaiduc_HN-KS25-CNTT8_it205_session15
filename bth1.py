inventory_stock = 100
total_revenue = 0.0

def print_menu():
        print(
        """
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
        """
    ) 
def add_stock(amount):
    global inventory_stock
    if not amount.isnumeric():
        print("số lượng phải là số")
    elif int(amount) <=0:
        print("Số lượng ko hợp lệ")
    else:
        amount = int(amount)
        inventory_stock += amount
    print(f"Đã nhập {amount} sản phẩm")
    print(f"Tồn kho hiện tại: {inventory_stock}")
    
def calculate_final_price(quantity, price):
    total_amount = quantity * price
    print(f"Tạm tính: ${total_amount}")
    if total_amount >= 1000:
        discount = total_amount * 0.1
        vat = total_amount * 0.08
        final_total = total_amount - discount + vat 
        print(f"giảm giá 10%: ${discount}")
        print(f"thuế VAT 8%: ${vat}")
        return final_total
    else:
        return total_amount

def process_sale(quantity, price):
    global inventory_stock
    global total_revenue
    if not quantity.isnumeric() or not price.isnumeric():
        print("Số không hợp lệ")
    elif int(quantity)<=0 or float(price) <= 0:
        print("Số không hợp lệ")
    elif inventory_stock < int(quantity):
        print(f"Không đỏ hàng trong kho, hiện chỉ còn {inventory_stock}")
    else:
        print("-> hoá đơn: ")
        print(f"Số lượng: {quantity} | Đơn giá: {price}")
        quantity = int(quantity)
        price = float(price)
        final_total = calculate_final_price(quantity, price)
        total_revenue += final_total
        inventory_stock -= quantity
        print(f"Tổng thanh toán: ${final_total}")
        print("Đã bán thành công")
def print_report():
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")
while True:
    print_menu()
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            amount = input("Nhập số lượng sản phẩm muốn thêm: ")
            add_stock(amount)
        case "2":
            quantity = input("Nhập số lượng mua: ")
            price = input("Nhập đơn giá ($): ")
            process_sale(quantity, price)
        case "3":
            print_report()

        case "4":
            print("Đang lưu dữ liệu...")
            print("Thoát chương trình thành công!")
            break

        case _:
            print("Lựa chọn không hợp lệ")
    