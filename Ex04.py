'''

input 
    num_forms int
    raw_data nme course id_std email
output
    show error
    
try-except bat error
loop 
string split("|")
    .strip
    .title
    .upper
    .lower
validate
    email has @
    len id_std >=5
    id_std + course
display result

'''

import sys

def main():
    try:
      
        count_str = input("Nhap so luong phieu dang ky: ")
        num_forms = int(count_str)
    except ValueError:
        print("So luong phieu dang ky khong hop le")
        return

    if num_forms <= 0:
        print("So luong phieu dang ky khong hop le")
        return

    for i in range(num_forms):
        raw_data = input(f"Nhap thong tin phieu {i+1} (Ten | Khoahoc | Ma | Email): ")
        
        parts = raw_data.split("|")

        if len(parts) != 4:
            print("Du lieu dang ky khong hop le. Bo qua phieu nay")
            continue
        
        raw_name = parts.strip()
        raw_course = parts.strip()
        raw_id = parts.strip()
        raw_email = parts.strip()
       
        normalized_name = raw_name.title()
        
       
        normalized_course = raw_course.title()
        
        normalized_id = raw_id.upper()
        
       
        normalized_email = raw_email.lower()
        
       
        if "@" not in normalized_email:
            print("Email khong hop le. Bo qua phieu nay")
            continue
        
       
        if len(normalized_id) < 5:
            print("Ma hoc vien khong hop le. Bo qua phieu nay")
            continue
        
        course_for_code = normalized_course.replace(" ", "-")
        confirmation_code = f"{normalized_id}_{course_for_code}"
        
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print(f"Học viên: {normalized_name}")
        print(f"Khóa học: {normalized_course}")
        print(f"Mã học viên: {normalized_id}")
        print(f"Email: {normalized_email}")
        print(f"Mã xác nhận: {confirmation_code}")
        print("") 

if __name__ == "__main__":
    pass
try:
    count_input = input("Nhap so luong phieu dang ky: ")
    num_forms = int(count_input)
except ValueError:
    print("So luong phieu dang ky khong hop le")
    import sys as _sys
    _sys.exit()


if num_forms <= 0:
    print("So luong phieu dang ky khong hop le")
    import sys as _sys
    _sys.exit()
for i in range(num_forms):
    raw_data = input(f"Nhap thong tin phieu {i+1} (Ten | Khoahoc | Ma | Email): ")
    
    parts = raw_data.split("|")
    
   
    if len(parts) != 4:
        print("Du lieu dang ky khong hop le. Bo qua phieu nay")
        continue
    
   
    raw_name = parts.strip()
    raw_course = parts.strip()
    raw_id = parts.strip()
    raw_email = parts.strip()
    
    normalized_name = raw_name.title()
    
    normalized_course = raw_course.title()
    
    normalized_id = raw_id.upper()
    
    normalized_email = raw_email.lower()
    
    
    if "@" not in normalized_email:
        print("Email khong hop le. Bo qua phieu nay")
        continue
    
    
    if len(normalized_id) < 5:
        print("Ma hoc vien khong hop le. Bo qua phieu nay")
        continue
    
    
    course_for_code = normalized_course.replace(" ", "-")
    confirmation_code = f"{normalized_id}_{course_for_code}"
    
   
    print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên: {normalized_name}")
    print(f"Khóa học: {normalized_course}")
    print(f"Mã học viên: {normalized_id}")
    print(f"Email: {normalized_email}")
    print(f"Mã xác nhận: {confirmation_code}")
    print("")