import os
import zipfile

zip_path = '/content/drive/MyDrive/Toy.v2i.yolov8.zip'

# Tạo thư mục để chứa dữ liệu giải nén
extract_path = '/content/datasets'

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

# Giải nén
with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall(extract_path)

print("✅ Đã giải nén xong!")