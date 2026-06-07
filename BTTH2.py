import functools

# ---------------------------------------------------------
# DỮ LIỆU TOÀN CỤC (Kèm theo 2 sản phẩm bẫy Edge Cases)
# ---------------------------------------------------------
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",          # Bẫy 1: Thiếu rating
    "P05-Cáp Sạc-150000VND-4.9"         # Bẫy 2: Lỗi chữ trong giá tiền
]

# ---------------------------------------------------------
# CÁC HÀM NGHIỆP VỤ ĐỘC LẬP
# ---------------------------------------------------------

def hien_thi_tem_nhan(danh_sach):
    """
    Chức năng 1: Hiển thị tem nhãn với format_map và F-String padding
    """
    print(f"\n{'-'*15} DANH SÁCH TEM NHÃN {'-'*15}")
    # Sử dụng Advanced F-string padding: < (căn trái), ^ (căn giữa)
    template = "Mã: {ma:<10} | Tên: {ten:<25} | Giá: {gia_str:<15} | Rating: {sao}*"
    
    for item in danh_sach:
        try:
            parts = item.split('-')
            # Bắt lỗi Bẫy 1: Thiếu dữ liệu (Data Integrity)
            if len(parts) < 4:
                raise IndexError
                
            # Tạo dictionary để dùng với format_map
            # Áp dụng F-String định dạng số (:,) cho giá tiền
            data = {
                "ma": parts[0],
                "ten": parts[1],
                "gia_str": f"{int(parts[2]):,} VND", # Sẽ văng ValueError nếu dính Bẫy 2
                "sao": parts[3]
            }
            print(template.format_map(data))
            
        except IndexError:
            print(f"[!] Bỏ qua sản phẩm [{item.split('-')[0]}] do sai cấu trúc dữ liệu (thiếu trường).")
        except ValueError:
            print(f"[!] Bỏ qua sản phẩm [{item.split('-')[0]}] do lỗi ép kiểu (Type Casting).")


def sap_xep_thong_minh(danh_sach):
    """
    Chức năng 2: Sắp xếp theo Rating giảm dần, Giá tăng dần
    """
    def sort_key(item):
        """Hàm xác định trọng số sắp xếp, xử lý an toàn dữ liệu lỗi"""
        parts = item.split('-')
        # Nếu thiếu dữ liệu hoặc sai định dạng số, đẩy xuống cuối danh sách (inf)
        if len(parts) < 4:
            return (float('inf'), float('inf'))
        try:
            rating = float(parts[3])
            price = int(parts[2])
            return (-rating, price)
        except ValueError:
            return (float('inf'), float('inf'))

    # Sắp xếp In-place
    danh_sach.sort(key=sort_key)
    
    print(f"\n{'-'*15} SẮP XẾP SẢN PHẨM {'-'*15}")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, item in enumerate(danh_sach, 1):
        print(f"{i}. {item}")
    return danh_sach


def tinh_tong_gia_tri(danh_sach):
    """
    Chức năng 3: Dùng List Comprehension trích xuất giá và reduce để tính tổng
    """
    # Dùng list comprehension kết hợp isdigit() để lọc bẫy 2
    prices = [
        int(item.split('-')[2]) 
        for item in danh_sach 
        if len(item.split('-')) >= 3 and item.split('-')[2].isdigit()
    ]
    
    # Dùng functools.reduce để cộng dồn tích lũy
    if prices:
        tong_gia = functools.reduce(lambda acc, val: acc + val, prices)
    else:
        tong_gia = 0
        
    print(f"\n{'-'*15} TỔNG GIÁ TRỊ KHO {'-'*15}")
    print(f"Tổng giá trị các mặt hàng hợp lệ hiện tại là: {tong_gia:,} VND.")
    return tong_gia


# ---------------------------------------------------------
# GIAO DIỆN HỆ THỐNG (MAIN LOOP)
# ---------------------------------------------------------
def main():
    while True:
        print(f"\n{'='*13} E-COMMERCE ANALYTICS {'='*13}")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("======================================================")
        
        lua_chon = input("Chọn chức năng (1-4): ").strip()
        
        if lua_chon == '1':
            hien_thi_tem_nhan(product_list)
        elif lua_chon == '2':
            sap_xep_thong_minh(product_list)
        elif lua_chon == '3':
            tinh_tong_gia_tri(product_list)
        elif lua_chon == '4':
            print("\nĐã đóng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")

# Chạy chương trình
if __name__ == "__main__":
    main()