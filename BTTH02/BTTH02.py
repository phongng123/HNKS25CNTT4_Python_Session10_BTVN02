running = True

while running:

    select = input("""
===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
Nhập lựa chọn của bạn (1-5): """)

    match select:
        case "1":
            sub_select = input("""
1. Thêm bài hát vào cuối danh sách
2. Chèn bài hát vào vị trí bất kỳ
Nhập lựa chọn của bạn: """)

            match sub_select:
                case "1":
                    song_name = input("Nhập tên bài hát: ").strip()
                    playlist.append(song_name)
                    print("Đã thêm bài hát thành công")
                    print(f"Số lượng bài hát hiện tại: {len(playlist)}")

                case "2":
                    song_name = input("Nhập tên bài hát: ").strip()
                    index = int(input("Nhập vị trí muốn chèn: "))
                    if index < 0 or index > len(playlist):
                        print("Vị trí không hợp lệ.")
                    else:
                        playlist.insert(index, song_name)
                        print("Đã chèn bài hát thành công")
                        print(f"Số lượng bài hát hiện tại: {len(playlist)}")
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "2":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")

            else:
                print("\n===== DANH SÁCH PHÁT =====")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")

        case "3":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                sub_select = input("""
1. Xóa theo tên bài hát
2. Xóa theo vị trí
Nhập lựa chọn của bạn: """)

                match sub_select:
                    case "1":
                        song_name = input("Nhập tên bài hát cần xóa: ").strip()
                        if song_name in playlist:
                            playlist.remove(song_name)
                            print(f"Đã xóa bài hát {song_name} khỏi danh sách")
                        else:
                            print("Không tìm thấy bài hát trong danh sách phát.")
                    case "2":
                        index = int(input("Nhập vị trí cần xóa: "))
                        if index <= 0 or index > len(playlist):
                            print("Vị trí không hợp lệ.")
                        else:
                            deleted_song = playlist.pop(index - 1)
                            print(f"Đã xóa bài hát {deleted_song} khỏi danh sách")
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "4":
            if len(playlist) == 0:
                print("Danh sách phát hiện đang trống!")
            else:
                sub_select = input("""
1. Sắp xếp danh sách theo bảng chữ cái
2. Trích xuất 3 bài hát đầu tiên
Nhập lựa chọn của bạn: """)

                match sub_select:
                    case "1":
                        playlist.sort()
                        print("Danh sách phát sau khi sắp xếp:")
                        for index, song in enumerate(playlist, start=1):
                            print(f"{index}. {song}")

                    case "2":
                        first_three = playlist[:3]
                        print("3 bài hát đầu tiên:")

                        for index, song in enumerate(first_three, start=1):
                            print(f"{index}. {song}")
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            running = False
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")