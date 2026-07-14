# 🍊 Dự án Nhận diện Trái cây bằng YOLOv8

Dự án này sử dụng mô hình học sâu **YOLOv8** để nhận diện và phân loại nhiều loại trái cây khác nhau từ hình ảnh. Dự án bao gồm các bước từ huấn luyện mô hình trên tập dữ liệu tùy chỉnh, đánh giá hiệu năng, cho đến việc xây dựng một ứng dụng web trực quan bằng **Streamlit** để người dùng có thể tải ảnh lên nhận diện trực tiếp.

---

## 🚀 Các Tính năng Chính
* **Huấn luyện Mô hình**: Fine-tune mô hình pre-trained `yolov8s` trên tập dữ liệu trái cây.
* **Giao diện Trực quan (Streamlit)**: 
  * Tải ảnh định dạng JPG, JPEG, PNG lên để nhận diện.
  * Hiển thị bounding box (khung nhận diện) cùng với tên quả và độ tin cậy.
  * Thống kê số lượng từng loại trái cây phát hiện được dưới dạng biểu đồ cột và biểu đồ tròn.
  * Xuất bảng thống kê kết quả ra file Excel/CSV.
* **Triển khai Online**: Dễ dàng đưa ứng dụng lên Streamlit Community Cloud để chia sẻ link cho mọi người sử dụng.

---

## 📁 Cấu trúc Thư mục Dự án

```text
├── .gitignore                   # Loại trừ các file/thư mục nặng (data, runs, .venv)
├── README.md                    # Hướng dẫn sử dụng dự án (Tiếng Việt)
├── app.py                       # Code ứng dụng web Streamlit
├── best.pt                      # Trọng số mô hình tốt nhất sau khi huấn luyện xong
├── main.ipynb                   # Jupyter Notebook chứa các bước huấn luyện & đánh giá model
└── requirements.txt             # Khai báo các thư viện phụ thuộc để chạy dự án
```

---

## 🛠️ Hướng dẫn Chạy ở Local

### 1. Yêu cầu Hệ thống
* Python phiên bản **3.8** trở lên.
* Đã cài đặt Git.

### 2. Cài đặt các thư viện cần thiết
Mở terminal tại thư mục dự án và chạy lệnh sau để kích hoạt môi trường ảo (nếu có) và cài đặt thư viện phụ thuộc:

```bash
# Kích hoạt môi trường ảo (tùy chọn)
# Windows:
.\.venv\Scripts\Activate.ps1   # (cho PowerShell)
.\.venv\Scripts\activate.bat   # (cho Command Prompt)

# Cài đặt thư viện:
pip install -r requirements.txt
```

### 3. Chạy Ứng dụng Web
Khởi chạy giao diện web nhận diện trái cây bằng lệnh:

```bash
streamlit run app.py
```
*Sau khi chạy, trình duyệt sẽ tự động mở trang web tại địa chỉ `http://localhost:8501`.*

### 4. Huấn luyện lại hoặc Đánh giá mô hình
Mở file [main.ipynb](main.ipynb) trên VS Code hoặc chạy `jupyter notebook` để thực hiện lại các bước huấn luyện trên tập dữ liệu trái cây tùy chỉnh.

---

## ☁️ Hướng dẫn Triển khai lên Internet (Streamlit Cloud)

1. Tạo một Repository mới trên GitHub và push toàn bộ code dự án lên đó.
2. Truy cập **[share.streamlit.io](https://share.streamlit.io/)** và đăng nhập bằng tài khoản GitHub của bạn.
3. Nhấp vào **Create app**, chọn repository của bạn, điền tên file chạy chính là `app.py` và nhấn **Deploy!**
4. Đợi hệ thống tự cài đặt môi trường và cung cấp đường dẫn để mọi người có thể sử dụng từ xa mà không cần chạy local.

---

## 📄 Bản quyền
Dự án được phân phối dưới giấy phép MIT License. Xem chi tiết tại file [LICENSE](LICENSE).
