try:
    num_tickets = int(input("Nhập số lượng phiếu đăng ký: "))
except ValueError:
    num_tickets = 0

if num_tickets <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(num_tickets):
        raw_ticket = input("\nNhập thông tin đăng ký: ")
        parts = raw_ticket.split('|')
        
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
            
        name = parts[0].strip().title()
        course = parts[1].strip().title()
        student_id = parts[2].strip().upper()
        email = parts[3].strip().lower()
        
        if '@' not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
            
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
            
        formatted_course = course.upper().replace(' ', '-')
        confirm_code = f"{student_id}_{formatted_course}"
        
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {name}")
        print(f"Khóa học: {course}")
        print(f"Mã học viên: {student_id}")
        print(f"Email: {email}")
        print(f"Mã xác nhận: {confirm_code}")