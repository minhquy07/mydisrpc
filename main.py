from pypresence import Presence
import time

# --- CẤU HÌNH CỦA BẠN ---
# 1. Copy Client ID từ Discord Developer Portal vào đây
client_id = '1520638846612668436' 

# 2. Thay đổi nội dung hiển thị theo ý bạn
RPC = Presence(client_id)
RPC.connect()

print("Đang kết nối tới Discord...")

RPC.update(
    state="Nhận code web / bot",            # Dòng trạng thái nhỏ
    details="Developer - Freelancer",       # Dòng trạng thái lớn
    large_image="ten_anh_cua_ban",          # Tên ảnh đã upload trong mục Art Assets
    large_text="My Profile",                # Chữ hiện khi di chuột vào ảnh
    buttons=[
        {"label": "My website", "url": "https://yourwebsite.com"},
        {"label": "Study Haven", "url": "https://discord.com"}
    ]
)

print("RPC đang chạy thành công!")

# Giữ chương trình chạy mãi mãi trên Cloud
while True:
    time.sleep(30)