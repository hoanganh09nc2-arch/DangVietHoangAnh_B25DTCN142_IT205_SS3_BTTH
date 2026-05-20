confirm = ""
while not (confirm == "n"):
    total_employees = int(input("Nhập số lượng nhân viên: "))
    for i in range(1, total_employees + 1):
        print("Nhân viên", i)
        name = input("Nhập tên nhân viên: ")
        day = int(input("Số ngày đi làm: "))

        if day > 20:
            evalute = "Nhân viên chuyên cần tốt"
        else:
            evalute = "Cần cải thiện chuyên cần "
        print(f"""
Thông tin nhân viên
Tên nhân viên: {name}
Số ngày đi làm: {day}
{evalute}
""")
    
    confirm = input("Tiếp tục chương trình? (y/n):")
