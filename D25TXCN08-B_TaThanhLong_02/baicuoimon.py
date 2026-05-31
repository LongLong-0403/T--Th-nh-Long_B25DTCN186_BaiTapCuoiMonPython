import json

players = []

while True:
    print("\n===== QUẢN LÝ CẦU THỦ BÓNG ĐÁ =====")
    print("1. Hiển thị danh sách cầu thủ")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật thông tin cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp danh sách cầu thủ")
    print("7. Thống kê cầu thủ theo danh hiệu")
    print("8. Thống kê số lượng theo danh hiệu")
    print("9. Hiển thị cầu thủ cao nhất / thấp nhất")
    print("10. Thoát")

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Nhập sai dữ liệu")
        continue

    match choice:

        case 1:
            try:
                file = open("data.json","r",encoding="utf8")
                players = json.load(file)
                file.close()
            except:
                print("Chưa có dữ liệu")

            print("{:<10}{:<20}{:<10}{:<10}{:<10}{:<15}{:<10}".format(
                "Mã","Tên","Trận","BT","KT","Điểm","Danh hiệu"
            ))

            for p in players:
                print("{:<10}{:<20}{:<10}{:<10}{:<10}{:<15}{:<10}".format(
                    p["ma_ct"],
                    p["ten_ct"],
                    p["so_tran"],
                    p["ban_thang"],
                    p["kien_tao"],
                    p["diem_thanh_tich"],
                    p["danh_hieu"]
                ))

        case 2:
            code = input("Nhập mã cầu thủ: ")

            exist = False

            for p in players:
                if p["ma_ct"] == code:
                    exist = True

            if exist:
                print("Mã cầu thủ đã tồn tại")

            else:
                name = input("Tên cầu thủ: ")

                while True:
                    try:
                        match_played = int(input("Số trận: "))
                        if match_played >= 0:
                            break
                    except:
                        pass

                while True:
                    try:
                        goal = int(input("Bàn thắng: "))
                        if goal >= 0:
                            break
                    except:
                        pass

                while True:
                    try:
                        assist = int(input("Kiến tạo: "))
                        if assist >= 0:
                            break
                    except:
                        pass

                point = (goal * 2) + assist

                if point > 40:
                    title = "Vàng"
                elif point > 20:
                    title = "Bạc"
                else:
                    title = "Đồng"

                new_player = {
                    "ma_ct":code,
                    "ten_ct":name,
                    "so_tran":match_played,
                    "ban_thang":goal,
                    "kien_tao":assist,
                    "diem_thanh_tich":point,
                    "danh_hieu":title
                }

                players.append(new_player)

                file = open("data.json","w",encoding="utf8")
                json.dump(players,file,ensure_ascii=False,indent=4)
                file.close()

                print("Thêm thành công")

        case 3:
            code = input("Nhập mã cầu thủ cần sửa: ")

            found = False

            for p in players:

                if p["ma_ct"] == code:

                    found = True

                    p["ban_thang"] = int(input("Bàn thắng mới: "))
                    p["kien_tao"] = int(input("Kiến tạo mới: "))

                    p["diem_thanh_tich"] = (
                        p["ban_thang"] * 2
                    ) + p["kien_tao"]

                    if p["diem_thanh_tich"] > 40:
                        p["danh_hieu"] = "Vàng"

                    elif p["diem_thanh_tich"] > 20:
                        p["danh_hieu"] = "Bạc"

                    else:
                        p["danh_hieu"] = "Đồng"

                    print("Đã cập nhật")

            if found == False:
                print("Không tìm thấy")

        case 4:
            code = input("Nhập mã cần xóa: ")

            for p in players:

                if p["ma_ct"] == code:

                    confirm = input(
                        "Bạn có chắc muốn xóa? y/n: "
                    )

                    if confirm.lower() == "y":

                        players.remove(p)

                        print("Đã xóa")

                    break

        case 5:

            key = input(
                "Nhập mã hoặc tên: "
            ).lower()

            found = False

            for p in players:

                if (
                    key in p["ten_ct"].lower()
                    or
                    key == p["ma_ct"].lower()
                ):

                    print(p)

                    found = True

            if found == False:
                print("Không tìm thấy")

        case 6:

            print("1. Điểm thành tích giảm dần")
            print("2. Bàn thắng giảm dần")

            choose = int(input("Chọn: "))

            if choose == 1:

                players.sort(
                    key=lambda x:x["diem_thanh_tich"],
                    reverse=True
                )

            elif choose == 2:

                players.sort(
                    key=lambda x:x["ban_thang"],
                    reverse=True
                )

            print("Đã sắp xếp")

        case 7:

            vang = 0
            bac = 0
            dong = 0

            for p in players:

                if p["danh_hieu"] == "Vàng":
                    vang += 1

                elif p["danh_hieu"] == "Bạc":
                    bac += 1

                else:
                    dong += 1

            print("Vàng:",vang)
            print("Bạc:",bac)
            print("Đồng:",dong)

        case 8:

            count = {}

            for p in players:

                title = p["danh_hieu"]

                if title not in count:
                    count[title] = 1

                else:
                    count[title] += 1

            print(count)

        case 9:

            if len(players) == 0:

                print("Danh sách rỗng")

            else:

                max_point = players[0]["diem_thanh_tich"]
                min_point = players[0]["diem_thanh_tich"]

                for p in players:

                    if p["diem_thanh_tich"] > max_point:
                        max_point = p["diem_thanh_tich"]

                    if p["diem_thanh_tich"] < min_point:
                        min_point = p["diem_thanh_tich"]

                print("----- CAO NHẤT -----")

                for p in players:

                    if p["diem_thanh_tich"] == max_point:

                        print(p)

                print("----- THẤP NHẤT -----")

                for p in players:

                    if p["diem_thanh_tich"] == min_point:

                        print(p)

        case 10:

            print("Thoát chương trình")

            break

        case _:

            print("Lựa chọn không hợp lệ")