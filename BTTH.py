import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename='arena_tickets.log'
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A",
        "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B",
        "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C",
        "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]

def display_tickets(tickets: list) -> None:
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    logging.info("User viewed ticket list.")
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<8} | {'Tên Khách Hàng':<20} | {'Giá Vé':<8} | {'Chỗ Ngồi':<8} | {'Trạng Thái'}")
    print("-" * 75)

    try:
        for ticket in tickets:
            t_id = ticket['ticket_id']
            name = ticket['buyer_name']
            price = ticket['price']
            status = ticket['status']
            seat_tuple = ticket['seat']

            seat_display = f"{seat_tuple[0]}-{seat_tuple[1]}"
            status_display = f"{status} [ĐÃ HỦY]" if status == "Cancelled" else status

            print(
                f"{t_id:<8} | {name:<20} | {price:<8.1f} | {seat_display:<8} | {status_display}")
        print("-" * 75)
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
        print("-" * 75)
        logging.error(f"Missing key while displaying ticket: {e}")


def book_ticket(tickets: list) -> None:
    print("\n--- ĐẶT VÉ MỚI ---")
    ticket_id = input("Nhập mã vé: ").strip()

    if not ticket_id:
        return

    if any(t.get("ticket_id", "").upper() == ticket_id.upper() for t in tickets):
        print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
        logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
        return

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price_input = input("Nhập giá vé: ").strip()
            price = float(price_input)
            if price <= 0:
                print("\nGiá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nGiá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    zone = input("Nhập khu vực ghế: ").strip().upper()

    while True:
        try:
            seat_num_input = input("Nhập số ghế: ").strip()
            seat_num = int(seat_num_input)
            if seat_num <= 0:
                print("\nSố ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (zone, seat_num)
    }

    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets: list) -> None:
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip().upper()

    target_ticket = None
    for t in tickets:
        if t.get("ticket_id", "").upper() == ticket_id:
            target_ticket = t
            break

    if not target_ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_zone = input("Nhập khu vực ghế mới: ").strip().upper()

    while True:
        try:
            new_seat_num_input = input("Nhập số ghế mới: ").strip()
            new_seat_num = int(new_seat_num_input)
            if new_seat_num <= 0:
                print("\nSố ghế phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nSố ghế phải là số nguyên. Vui lòng nhập lại.")

    target_ticket["seat"] = (new_zone, new_seat_num)
    print(
        f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_zone}-{new_seat_num}.")
    logging.info(
        f"Seat changed for ticket {ticket_id} to {new_zone}-{new_seat_num}")


def cancel_ticket(tickets: list) -> None:
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip().upper()

    target_ticket = None
    for t in tickets:
        if t.get("ticket_id", "").upper() == ticket_id:
            target_ticket = t
            break

    if not target_ticket:
        print(f"\nKhông tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")
        return

    if target_ticket["status"] == "Cancelled":
        print(f"\nVé {ticket_id} đã ở trạng thái Cancelled trước đó.")
        return

    target_ticket["status"] = "Cancelled"
    print(f"\nThành công: Vé {ticket_id} đã được hủy.")
    logging.warning(f"Ticket {ticket_id} has been cancelled.")


def calculate_total_revenue(ticket_list: list) -> float:
    total = 0.0
    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]
    return total


def calculate_revenue(tickets: list) -> None:
    print("\n--- BÁO CÁO DOANH THU ---")
    booked_count = sum(1 for t in tickets if t.get("status") == "Booked")
    cancelled_count = sum(1 for t in tickets if t.get("status") == "Cancelled")

    valid_revenue = 0.0
    try:
        valid_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {booked_count}")
        print(f"Tổng số vé đã hủy: {cancelled_count}")
        print(f"Tổng doanh thu hợp lệ: {valid_revenue:,}")
        logging.info(f"Revenue report generated. Total: {valid_revenue}")
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print(f"Tổng doanh thu hợp lệ: {valid_revenue}")
        logging.error(f"Missing key while calculating revenue: {e}")


while True:
    print("\n=== HỆ THỐNG QUẢN LÝ VÉ RIKKEI ESPORTS ===")
    print("1. Xem danh sách vé đã bán")
    print("2. Đặt vé mới")
    print("3. Đổi chỗ ngồi (Cập nhật vé)")
    print("4. Hủy vé")
    print("5. Báo cáo doanh thu")
    print("6. Thoát chương trình")
    print("========================================")

    choice = input("Chọn chức năng (1-6): ").strip()

    if choice == "1":
        display_tickets(ticket_db)
    elif choice == "2":
        book_ticket(ticket_db)
    elif choice == "3":
        change_seat(ticket_db)
    elif choice == "4":
        cancel_ticket(ticket_db)
    elif choice == "5":
        calculate_revenue(ticket_db)
    elif choice == "6":
        print("\nCảm ơn bạn đã sử dụng hệ thống quản lý vé Rikkei Esports.")
        logging.info("Ticket management system closed.")
        break
    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

