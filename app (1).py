from flask import Flask, render_template, request, jsonify
import pyodbc

app = Flask(__name__)

def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost\\SQLEXPRESS;"
        "DATABASE=ChatBot;"
        "UID=sa;"
        "PWD=268806;"   
        "TrustServerCertificate=yes;"
    )

def xu_ly_cau_hoi(cau_hoi):
    cau_hoi = cau_hoi.lower()
    conn = get_connection()
    cursor = conn.cursor()

   
    if "điểm chuẩn" in cau_hoi or "điểm" in cau_hoi:
        cursor.execute("""
            SELECT n.TenNganh, d.Nam, d.DiemChuan, d.PhuongThucXetTuyen
            FROM DiemChuan d
            JOIN NganhHoc n ON d.MaNganh = n.MaNganh
            ORDER BY d.Nam DESC
        """)
        rows = cursor.fetchall()
        if rows:
            ket_qua = " **Điểm chuẩn các ngành:**\n\n"
            for r in rows:
                ket_qua += f"• {r.TenNganh} – Năm {r.Nam}: **{r.DiemChuan} điểm** ({r.PhuongThucXetTuyen})\n"
            return ket_qua


    elif "học phí" in cau_hoi or "tiền" in cau_hoi or "phí" in cau_hoi:
        cursor.execute("""
            SELECT n.TenNganh, h.NamHoc, h.HocPhi, h.HocBong
            FROM HocPhi h
            JOIN NganhHoc n ON h.MaNganh = n.MaNganh
            ORDER BY h.NamHoc DESC
        """)
        rows = cursor.fetchall()
        if rows:
            ket_qua = " **Học phí các ngành:**\n\n"
            for r in rows:
                ket_qua += f"• {r.TenNganh} – Năm {r.NamHoc}: **{r.HocPhi:,.0f}đ** (Học bổng: {r.HocBong:,.0f}đ)\n"
            return ket_qua

    elif "ngành" in cau_hoi or "học gì" in cau_hoi or "chuyên ngành" in cau_hoi:
        cursor.execute("""
            SELECT n.TenNganh, n.ChiTieu, n.MoTa, k.TenKhoa
            FROM NganhHoc n
            JOIN Khoa k ON n.MaKhoa = k.MaKhoa
        """)
        rows = cursor.fetchall()
        if rows:
            ket_qua = " **Các ngành đào tạo:**\n\n"
            for r in rows:
                ket_qua += f"• **{r.TenNganh}** (Khoa: {r.TenKhoa})\n"
                ket_qua += f"  Chỉ tiêu: {r.ChiTieu} | {r.MoTa}\n\n"
            return ket_qua

    elif "chương trình" in cau_hoi or "tín chỉ" in cau_hoi or "việc làm" in cau_hoi:
        cursor.execute("""
            SELECT n.TenNganh, c.ThoiGian, c.TinChi, c.ChuanDauRa, c.CoHoiViecLam
            FROM ChuongTrinhDaoTao c
            JOIN NganhHoc n ON c.MaNganh = n.MaNganh
        """)
        rows = cursor.fetchall()
        if rows:
            ket_qua = " **Chương trình đào tạo:**\n\n"
            for r in rows:
                ket_qua += f"• **{r.TenNganh}**\n"
                ket_qua += f"  Thời gian: {r.ThoiGian} | Tín chỉ: {r.TinChi}\n"
                ket_qua += f"  Chuẩn đầu ra: {r.ChuanDauRa}\n"
                ket_qua += f"  Việc làm: {r.CoHoiViecLam}\n\n"
            return ket_qua


    elif "khoa" in cau_hoi:
        cursor.execute("SELECT * FROM Khoa")
        rows = cursor.fetchall()
        if rows:
            ket_qua = " **Các khoa trong trường:**\n\n"
            for r in rows:
                ket_qua += f"• **{r.TenKhoa}** – Trưởng khoa: {r.TenTruongKhoa} (thành lập {r.NamThanhLap})\n"
            return ket_qua

   
    return (" Mình chưa hiểu câu hỏi của bạn.\n\n"
            "Bạn có thể hỏi về:\n"
            " Điểm chuẩn các ngành\n"
            " Học phí và học bổng\n"
            " Ngành học có gì\n"
            " Chương trình đào tạo\n"
            " Khoa trong trường")


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    cau_hoi = request.json.get("message", "")
    tra_loi = xu_ly_cau_hoi(cau_hoi)
    return jsonify({"reply": tra_loi})

if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)