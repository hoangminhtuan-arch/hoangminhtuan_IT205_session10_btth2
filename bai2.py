playlist = ["Shape of You", "Blinding Lights", "Perfect"]


while True:
    choice = input('''
========================================                   
MENU QUẢN LÝ DANH SÁCH PHÁT
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình
========================================
Nhập Lựa chọn của bạn: ''')
    
    match choice:
        case "1":
            print('''
------THÊM BAI HÁT-------
1. Thêm vào cuối danh sách
2. Chèn vào vị tri cụ thể
---''') 
            choice2 = int(input("Nhap lua chon(1-2): "))
            name_song = input("Nhap ten bai hat: ")
            if(choice2 == 1):
                playlist.append(name_song)
                print("Them bai hat thanh cong!!!")
                print(f"So luong bai hat hien tai trong playlist la {len(playlist)}")
            elif(choice2 == 2):
                index = int(input(f"Nhap thu tu can chen(0-{len(playlist)}): "))
                playlist.insert(index,name_song)
                print("Them bai hat thanh cong!!!")
                print(f"So luong bai hat hien tai trong playlist la {len(playlist)}")
            else:
                print("Lua chon cua ban khong hop le!!!")
        case "2":
            print("--- DANH SÁCH PHÁT ---")
            for i,v in enumerate(playlist):
                print(f"{i+1}. {v}")
            

            print(f"Tong so bai hat: {len(playlist)} bai")

        case "3":
            print('''
--- XÓA BÀI HÁT ---
1. Xóa theo tên bài hát
2. Xóa theo số thứ tự''')
            
            choice3 = int(input("Nhap lua chon: "))
            found = False
            if(choice3 == 1):
                name_delete = input("Nhap ten bai hat can xoa: ")
                for i in playlist:
                    if(i == name_delete):
                        playlist.remove(name_delete)
                        found = True
                        break
                if not found:
                    print("Lua chon chon khong hop le!!!")
            elif(choice3 == 2):
                number_delete = int(input(f"Nhap so thu tu can xoa(1-{len(playlist)}): "))
                if(1 <= number_delete <= len(playlist)):
                    playlist.pop(number_delete - 1)
                else:
                    print("Lua chon khong hop le!!!")
            else:
                print("Lua chon khong hop le!!!")

        case "4":
            print('''
--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên
''')
            choice4 = int(input("Nhap lua chon cua ban: "))
            if(choice4 == 1):
                playlist.sort()
                print("Danh sách phát sau khi sắp xếp:")
                for i,v in enumerate(playlist, start=1):
                    print(f"{i}. {v}")
            elif(choice4 == 2):
                first_three = playlist[:3]
                print("3 bài hát đầu tiên:")

                for i,v in enumerate(first_three, start=1):
                    print(f"{i}. {v}")
            else:
                print("Lua chon khong hop le!!!")
        
        case "5":
            print("Thoat chuong trinh!!!")
            break
        case _:
            print("lua cho khong hop le!!!")

