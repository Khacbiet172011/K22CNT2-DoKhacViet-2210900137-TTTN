from flask import Flask, render_template, abort

app = Flask(__name__)

CHEMICALS = [
    {"id": 1, "name": "Potassium", "img": "img/hoachat1.jpg", "desc": "Hóa chất Potassium chất lượng cao"},
    {"id": 2, "name": "Axit Cromic (CrO3) Nga", "img": "img/hoachat2.jpg", "desc": "Axit Cromic nhập khẩu Nga"},
    {"id": 3, "name": "Axit Cromic (CrO3) Thổ Nhĩ Kì", "img": "img/hoachat3.jpg", "desc": "Axit Cromic nhập khẩu Thổ Nhĩ Kì"},
    {"id": 4, "name": "Chromic Acid (CrO3)", "img": "img/hoachat4.jpg", "desc": "Chromic Acid tiêu chuẩn công nghiệp"},
]

FERTILIZERS = [
    {"id": 101, "name": "SODIUM CHLORATE", "img": "img/phanbon1.jpg", "desc": "Phân bón Sodium Chlorate"},
    {"id": 102, "name": "SODIUM NITRATE (NaNO3)", "img": "img/phanbon2.jpg", "desc": "Phân bón Sodium Nitrate"},
    {"id": 103, "name": "SODIUM NITRITE (NaNO2)", "img": "img/phanbon3.jpg", "desc": "Phân bón Sodium Nitrite"},
    {"id": 104, "name": "POTASSIUM NITRATE", "img": "img/phanbon4.jpg", "desc": "Phân bón Potassium Nitrate"},
]
NEWS = [
    {
        "id": 1,
        "title": "Thị trường hóa chất đầu năm nhiều biến động",
        "summary": "Giá một số mặt hàng hóa chất và phân bón có sự điều chỉnh trong thời gian gần đây.",
        "content": "Trong thời gian gần đây, thị trường hóa chất và phân bón ghi nhận nhiều biến động..."
    },
    {
        "id": 2,
        "title": "Nhu cầu phân bón phục vụ nông nghiệp tăng cao",
        "summary": "Nông nghiệp bước vào vụ mùa mới khiến nhu cầu phân bón tăng mạnh.",
        "content": "Theo thống kê, nhu cầu phân bón trong nước tăng do bước vào vụ mùa..."
    },
    {
        "id": 3,
        "title": "Gemachem mở rộng kho bãi và hệ thống vận chuyển",
        "summary": "Gemachem đầu tư mở rộng kho hàng nhằm nâng cao năng lực cung ứng.",
        "content": "Nhằm đáp ứng tốt hơn nhu cầu của khách hàng, Gemachem đã mở rộng hệ thống kho bãi..."
    }
]
JOBS = [
    {
        "id": 1,
        "title": "Nhân viên Kinh doanh Hóa chất",
        "location": "Hà Nội",
        "type": "Toàn thời gian",
        "salary": "Thỏa thuận",
        "deadline": "30/03/2026",
        "summary": "Tìm kiếm khách hàng, tư vấn sản phẩm hóa chất, chăm sóc khách hàng.",
        "requirements": [
            "Tốt nghiệp Cao đẳng/Đại học (ưu tiên khối Kinh tế/Hóa).",
            "Giao tiếp tốt, chịu được áp lực doanh số.",
            "Có kinh nghiệm bán hàng là lợi thế."
        ],
        "benefits": [
            "Lương + hoa hồng + thưởng.",
            "Đào tạo kiến thức sản phẩm.",
            "Môi trường chuyên nghiệp, cơ hội phát triển."
        ]
    },
    {
        "id": 2,
        "title": "Nhân viên Kho vận",
        "location": "Long Biên, Hà Nội",
        "type": "Toàn thời gian",
        "salary": "8–12 triệu",
        "deadline": "15/04/2026",
        "summary": "Sắp xếp kho, kiểm kê, hỗ trợ xuất nhập hàng và phối hợp vận chuyển.",
        "requirements": [
            "Sức khỏe tốt, cẩn thận, trung thực.",
            "Biết sử dụng Excel cơ bản là lợi thế.",
            "Ưu tiên có kinh nghiệm kho vận."
        ],
        "benefits": [
            "Phụ cấp ăn ca/đi lại.",
            "Đóng BHXH theo quy định.",
            "Thưởng lễ/tết."
        ]
    },
    {
        "id": 3,
        "title": "Kỹ thuật viên Tư vấn Sản phẩm Phân bón",
        "location": "Hà Nội / Đi công tác",
        "type": "Toàn thời gian",
        "salary": "Thỏa thuận",
        "deadline": "20/04/2026",
        "summary": "Tư vấn kỹ thuật sử dụng phân bón, hỗ trợ khách hàng và phối hợp kinh doanh.",
        "requirements": [
            "Tốt nghiệp ngành Nông học/Công nghệ sinh học (ưu tiên).",
            "Kỹ năng tư vấn, thuyết trình tốt.",
            "Sẵn sàng đi công tác khi cần."
        ],
        "benefits": [
            "Lương + phụ cấp công tác.",
            "Đào tạo nâng cao chuyên môn.",
            "Cơ hội thăng tiến."
        ]
    }
]


# TRANG CHỦ
@app.route("/")
def home():
    return render_template(
        "index.html",
        chemicals=CHEMICALS[:3],
        fertilizers=FERTILIZERS[:3]
    )

# TRANG SẢN PHẨM
@app.route("/san-pham")
def products():
    return render_template(
        "products.html",
        chemicals=CHEMICALS,
        fertilizers=FERTILIZERS
    )

# TRANG GIỚI THIỆU
@app.route("/gioi-thieu")
def about():
    return render_template("about.html")
@app.route("/dich-vu")
def services():
    return render_template("services.html")

@app.route("/tin-tuc")
def news():
    return render_template("news.html", news=NEWS)

@app.route("/tin-tuc/<int:nid>")
def news_detail(nid):
    item = next((n for n in NEWS if n["id"] == nid), None)
    return render_template("news_detail.html", item=item)



# CHI TIẾT SẢN PHẨM
@app.route("/product/<int:pid>")
def product_detail(pid):
    all_products = CHEMICALS + FERTILIZERS
    product = next((p for p in all_products if p["id"] == pid), None)
    if not product:
        abort(404)
    return render_template("product_detail.html", product=product)

if __name__ == "__main__":
    app.run(debug=True)
