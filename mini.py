parking_lot = []
next_id = 1

while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ").strip()

    if not choice.isdigit():
        print("ERR-01: Lựa chọn không hợp lệ!")
        continue

    match choice:

        case "1":
            print("\n--- CHECK-IN XE ---")

            plate = input("Nhập biển số xe: ").strip()

            if plate == "":
                print("ERR-02: Biển số xe không được để trống!")
                continue

            duplicate = False

            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    duplicate = True
                    break

            if duplicate:
                print("ERR-03: Biển số đã tồn tại trong bãi!")
                continue

            while True:
                print("1. Xe máy")
                print("2. Ô tô")

                vehicle_type = input("Chọn loại xe: ").strip()

                if vehicle_type == "1":
                    vehicle_type = "Xe máy"
                    break

                elif vehicle_type == "2":
                    vehicle_type = "Ô tô"
                    break

                print("ERR-05: Loại xe không hợp lệ!")

            while True:
                entry_time = input("Nhập giờ vào (0-23): ").strip()

                if entry_time.isdigit():
                    entry_time = int(entry_time)

                    if 0 <= entry_time <= 23:
                        break

                print("ERR-06: Giờ vào không hợp lệ!")

            vehicle = {
                "id": next_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }

            parking_lot.append(vehicle)

            print("CHECK-IN THÀNH CÔNG!")
            print(vehicle)

            next_id += 1

        case "2":
            print("\n--- DANH SÁCH XE TRONG BÃI ---")

            if len(parking_lot) == 0:
                print("ERR-07: Bãi xe hiện đang trống!")
            else:
                print("-" * 60)
                print(f"{'ID':<5}{'BIỂN SỐ':<15}{'LOẠI XE':<15}{'GIỜ VÀO':<10}")
                print("-" * 60)

                for vehicle in parking_lot:
                    print(
                        f"{vehicle['id']:<5}"
                        f"{vehicle['plate']:<15}"
                        f"{vehicle['type']:<15}"
                        f"{vehicle['entry_time']:<10}"
                    )

                print("-" * 60)

        case "3":
            print("\n--- TÌM KIẾM XE ---")

            plate = input("Nhập biển số cần tìm: ").strip()

            if plate == "":
                print("ERR-02: Biển số không được để trống!")
                continue

            found = False

            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    print("TÌM THẤY XE:")
                    print(vehicle)
                    found = True
                    break

            if not found:
                print("ERR-04: Không tìm thấy xe!")

        case "4":
            print("\n--- CHECK-OUT XE ---")
            plate = input("Nhập biển số xe: ").strip()
            if plate == "":
                print("ERR-02: Biển số không được để trống!")
                continue
            found_vehicle = None
            for vehicle in parking_lot:
                if vehicle["plate"].lower() == plate.lower():
                    found_vehicle = vehicle
                    break
            if found_vehicle is None:
                print("ERR-04: Không tìm thấy xe!")
                continue
            while True:
                exit_time = input("Nhập giờ ra (0-23): ").strip()
                if exit_time.isdigit():
                    exit_time = int(exit_time)
                    if 0 <= exit_time <= 23:
                        if exit_time >= found_vehicle["entry_time"]:
                            break
                        print("ERR-08: Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                        continue
                print("ERR-09: Giờ ra không hợp lệ!")
            parking_hours = exit_time - found_vehicle["entry_time"]
            if found_vehicle["type"] == "Xe máy":
                fee = parking_hours * 5000
            else:
                fee = parking_hours * 20000
            print("\nCHECK-OUT THÀNH CÔNG")
            print(f"Biển số   : {found_vehicle['plate']}")
            print(f"Loại xe   : {found_vehicle['type']}")
            print(f"Giờ vào   : {found_vehicle['entry_time']}")
            print(f"Giờ ra    : {exit_time}")
            print(f"Số giờ gửi: {parking_hours}")
            print(f"Phí gửi xe: {fee:,} VNĐ")
            parking_lot.remove(found_vehicle)
        case "5":
            print("Đã thoát chương trình!")
            break
        case _:
            print("ERR-01: Lựa chọn không hợp lệ!")