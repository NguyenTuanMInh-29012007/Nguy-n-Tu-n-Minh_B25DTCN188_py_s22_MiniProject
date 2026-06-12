import logging

devices_list = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200,
        "new_index": 4500,
        "status": "Normal",  # &Normal
    },
    {
        "id": "M02",
        "location": "Assembly Line B",
        "old_index": 2300,
        "new_index": 8500,
        "status": "Overload",
    },
]


logging.basicConfig(
    level=logging.DEBUG,  # Nhìn thấy toàn bộ luồng điều tra từ mức DEBUG trở lên
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


def show_devices(devices_list):
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
    else:
        print(
            f"{'MÃ THIẾT BỊ':<12} | {'VỊ TRÍ PHÂN XƯỞNG':<25} | {'CHỈ SỐ CŨ':>12} | {'CHỈ SỐ MỚI':>12} | {'TRẠNG THÁI':<12}"
        )
        print("-" * 90)
        for device in devices_list:
            print(
                f"{device['id']:<12} | {device['location']:<25} | {device['old_index']:>12,} | {device['new_index']:>12,} | {device['status']:<12}"
            )
        print("-" * 90)


# case 2
def validate_id(devices_list, id):
    for device in devices_list:
        if id == device["id"]:
            return device
    return False


def validate_index(old_index, new_index):
    while True:
        try:
            old_index = float(old_index)
            if old_index < 0:
                print("Chỉ số phải Lớn hơn 0!")
                continue
            else:
                break
        except ValueError:
            print("Giá trị nhập không hợp lệ!")
        break

    while True:
        try:
            new_index = float(new_index)
            if new_index < 0:
                print("Chỉ số phải Lớn hơn 0!")
                continue
            elif new_index < old_index:
                print("Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                new_index = input("Nhập lại chỉ số mới: ")
                continue
            else:
                break
        except ValueError:
            print("Giá trị nhập không hợp lệ!")

    return old_index, new_index


def update_indices(devices_list):
    id = input("Nhập Mã thiết bị: ").strip().upper()
    while id == "":
        id = input("MÃ không được để trống! Vui lòng nhập lại: ").strip().upper()

    device = validate_id(devices_list, id)
    if not device:
        print("[Lỗi]: Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return

    old_index = input("Nhập chỉ số cũ: ")
    new_index = input("Nhập chỉ số Mới: ")
    old_index, new_index = validate_index(old_index, new_index)

    device["old_index"] = old_index
    device["new_index"] = new_index
    print(f"Cập nhật thành công MÃ {id}!")



def trigger_overload_alert(devices_list):
    print("--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ---")
    id = input("Nhập Mã thiết bị: ").strip().upper()
    while id == "":
        id = input("MÃ không được để trống! Vui lòng nhập lại: ").strip().upper()

    device = validate_id(devices_list, id)
    if not device:
        print("[Lỗi]: Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return
    
    
    electricity_consumption = device['new_index'] - device['old_index']

    if device['status'] == 'Overload':
        print("[Lỗi]: Thao tác này bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
    elif electricity_consumption > 5000:
        print(f"Tìm thấy thiết bị tại: {device['location']} (Lượng điện tiêu thụ: {electricity_consumption} kWh)")
        logging.warning(f"[Cảnh báo]: Thiết bị {id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        device['status'] = 'Overload'
        print(f"[Thành công]: Thiết bị {id} đã được kích hoạt trạng thái OVERLOAD!")
    else:
        print(f"[Thông báo]: Thiết bị {id} có mức tiêu thụ an toàn ({electricity_consumption} kWh). Không kích hoạt cảnh báo")
        


def calculate_energy_financials(devices_list):
    print("--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")

    if not devices_list:
        print("[Lỗi]: Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return
    
    price = 0
    final_price = 0
    total_consumption = 0

    for device in devices_list:
        electricity_consumption = device['new_index'] - device['old_index']
        total_consumption += electricity_consumption


    if total_consumption >= 50000:
        discount = 3
    else:
        discount = 0

    price += total_consumption * 3000

    final_price = price * (1 - (discount/100))
    
    return total_consumption,discount , final_price 


def main():
    while True:
        choice = input(f"""
    {"-" * 50}
            SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
    {"-" * 50}
    1. Xem danh sách thiết bị giám sát
    2. Cập nhật chỉ số điện tiêu thụ (check-in)
    3. Kích hoạt trạng thái cảnh báo quá tải
    4. Tính tổng lượng điện & Chi phí năng lượng
    5. Thoát chương trình 
    {"-" * 50}
    Chọn chức năng (1-5):""")
        match choice:
            case "1":
                show_devices(devices_list)
            case "2":
                update_indices(devices_list)
            case '3':
                trigger_overload_alert(devices_list)
            case '4':
                total_consumption,discount , final_price = calculate_energy_financials(devices_list)

                print(f"Tổng lượng điện tiêu thụ thực tế: {total_consumption} kWh")
                print(f"Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount}%")
                print(f"Tổng chi phí năng lượng phải trả sau chiết khấu: {final_price:,.0f} VND")
            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ...")
                logging.info("System shutdown và kết thúc.")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại (1-5): ")


if __name__ == "__main__":
    main()
