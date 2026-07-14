import streamlit as st
from ultralytics import YOLO
from PIL import Image
import cv2
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề
st.set_page_config(page_title="🍎 Ứng dụng nhận diện trái cây", layout="centered")
st.title("🍊 Nhận diện loại hoa quả bằng YOLOv8")

# ================================
# Load mô hình
# ================================
@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

# ================================
# Upload ảnh
# ================================
uploaded = st.file_uploader("📸 Tải ảnh lên để nhận dạng", type=["jpg", "jpeg", "png"])

if uploaded:
    # Hiển thị ảnh gốc
    image = Image.open(uploaded)
    st.image(image, caption="Ảnh gốc", use_container_width=True)

    # ================================
    # Chạy dự đoán
    # ================================
    results = model.predict(image)
    result_img = results[0].plot()  # ảnh có bounding box
    st.image(result_img, caption="Kết quả nhận dạng", use_container_width=True)

    # ================================
    # Xử lý dữ liệu thống kê
    # ================================
    boxes = results[0].boxes
    if boxes is not None and len(boxes) > 0:
        cls = boxes.cls.cpu().numpy()
        conf = boxes.conf.cpu().numpy()
        names = results[0].names

        # Tạo DataFrame
        data = [{"Loại quả": names[int(c)], "Độ tin cậy": round(float(cf), 2)} for c, cf in zip(cls, conf)]
        df = pd.DataFrame(data)

        # Đếm & thống kê
        count_by_class = df["Loại quả"].value_counts().to_dict()
        avg_conf_by_class = df.groupby("Loại quả")["Độ tin cậy"].mean().round(2).to_dict()

        # ================================
        # Hiển thị bảng kết quả
        # ================================
        st.subheader("📊 Thống kê nhận dạng")
        st.dataframe(df, use_container_width=True)

        # In ra kết quả tóm tắt
        for fruit in count_by_class:
            st.write(f"- **{fruit}**: {count_by_class[fruit]} quả (Độ tin cậy TB: {avg_conf_by_class[fruit]})")

        # ================================
        # Biểu đồ thống kê
        # ================================
        st.subheader("📈 Biểu đồ thống kê")

        # Biểu đồ cột
        fig1, ax1 = plt.subplots(figsize=(5,3))
        ax1.bar(count_by_class.keys(), count_by_class.values(), color='orange')
        ax1.set_title("Số lượng từng loại trái cây được phát hiện")
        ax1.set_xlabel("Loại trái cây")
        ax1.set_ylabel("Số lượng")
        st.pyplot(fig1)

        # Biểu đồ tròn
        fig2, ax2 = plt.subplots(figsize=(4,4))
        ax2.pie(count_by_class.values(), labels=count_by_class.keys(), autopct='%1.1f%%', startangle=90)
        ax2.set_title("Tỉ lệ phần trăm từng loại trái cây")
        st.pyplot(fig2)

        # ================================
        # Xuất file Excel
        # ================================
        st.download_button(
            label="💾 Tải kết quả Excel",
            data=df.to_csv(index=False).encode('utf-8'),
            file_name="ket_qua_nhan_dang.csv",
            mime="text/csv"
        )
    else:
        st.warning("❌ Không phát hiện đối tượng nào trong ảnh.")
else:
    st.info("⬆️ Hãy tải một ảnh lên để bắt đầu nhận dạng.")