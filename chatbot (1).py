import pyodbc

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=ChatBot;"
        "UID=sa;"
        "PWD=268806;"   
        "TrustServerCertificate=yes;"
)

cursor = conn.cursor()

# Bảng Khoa
print("=" * 50)
print("BẢNG KHOA")
print("=" * 50)
cursor.execute("SELECT * FROM Khoa")
for row in cursor.fetchall():
    print(f"  Mã: {row.MaKhoa} | Tên: {row.TenKhoa} | Năm thành lập: {row.NamThanhLap}")

# Bảng NganhHoc 
print("\n" + "=" * 50)
print("BẢNG NGÀNH HỌC")
print("=" * 50)
cursor.execute("SELECT * FROM NganhHoc")
for row in cursor.fetchall():
    print(f"  Mã: {row.MaNganh} | Tên: {row.TenNganh} | Chỉ tiêu: {row.ChiTieu}")

#Bảng DiemChuan
print("\n" + "=" * 50)
print("BẢNG ĐIỂM CHUẨN")
print("=" * 50)
cursor.execute("SELECT * FROM DiemChuan")
for row in cursor.fetchall():
    print(f"  Ngành: {row.MaNganh} | Năm: {row.Nam} | Điểm: {row.DiemChuan} | PT: {row.PhuongThucXetTuyen}")

#  Bảng HocPhi 
print("\n" + "=" * 50)
print("BẢNG HỌC PHÍ")
print("=" * 50)   
cursor.execute("SELECT * FROM HocPhi")
for row in cursor.fetchall():
    print(f"  Ngành: {row.MaNganh} | Năm: {row.NamHoc} | Học phí: {row.HocPhi:,.0f}đ | Học bổng: {row.HocBong:,.0f}đ")

# Bảng ChuongTrinhDaoTao 
print("\n" + "=" * 50)
print("BẢNG CHƯƠNG TRÌNH ĐÀO TẠO")
print("=" * 50)
cursor.execute("SELECT * FROM ChuongTrinhDaoTao")
for row in cursor.fetchall():
    print(f"  Ngành: {row.MaNganh} | Thời gian: {row.ThoiGian} | Tín chỉ: {row.TinChi}")
    print(f"    Chuẩn đầu ra: {row.ChuanDauRa}")
    print(f"    Việc làm: {row.CoHoiViecLam}")

conn.close()
print("\n" + "=" * 50)
print("Kết nối thành công! Dữ liệu hiển thị đầy đủ.")