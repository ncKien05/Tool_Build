# VUI LÒNG ĐỌC file manual.txt trước khi sử dụng
import smtplib
import time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import os
import csv

file_contains_recipient_information = 'infor.csv'

recipient = []
try:
    with open(file_contains_recipient_information, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            recipient.append(row)
except Exception as n:
    print(f"Lỗi đọc file CSV: {n}")
    exit()

def send_bulk_emails():
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    SENDER_EMAIL = 'vutaixd2004@gmail.com'  # Thay bằng email của bạn
    SENDER_PASSWORD = 'acye wsfr jvkx zwmd' # Thay bằng mật khẩu ứng dụng gồm 16 ký tự

    ATTACHMENT_PATH = None   # Nếu không có để là None
    
    # --- Kết nối đến server SMTP ---
    try:
        print("--- Đang kết nối đến server Gmail... ---")
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        print("✅ Kết nối và đăng nhập thành công!")
    except Exception as e:
        print(f"❌ Lỗi kết nối hoặc đăng nhập thất bại: {e}")
        return
    
    for index, person in enumerate(recipient, start=1):
        receiver_email = person["email"]
        receiver_name = person["name"]
        
        # Khởi tạo gói tin email
        msg = MIMEMultipart()
        msg['From'] = SENDER_EMAIL
        msg['To'] = receiver_email
        msg['Subject'] = f"Thư chúc mừng - Gửi {receiver_name}"
        
        html_content = f"""
        <html>
            <body>
                <p>Xin chào <b>{receiver_name}</b>,</p>
                <p>Chúng tôi chúc mừng bạn đã trúng giải độc đắc tháng này.</p>
                <p>Vui lòng xem chi tiết trong file đính kèm.</p>
                <br>
                <p>Trân trọng,<br><b>Đội ngũ Ban tổ chức</b></p>
            </body>
        </html>
        """   
        msg.attach(MIMEText(html_content, 'html')) 
    
        if ATTACHMENT_PATH and os.path.exists(ATTACHMENT_PATH):
            filename = os.path.basename(ATTACHMENT_PATH)
            with open(ATTACHMENT_PATH, "rb") as attachment:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(attachment.read())
                
            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename= {filename}",
            )
            msg.attach(part)
            
        # Tiến hành gửi
        try:
            server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
            print(f"[{index}] Gửi thành công đến: {receiver_name} ({receiver_email})")
        except Exception as e:
            print(f"❌ [{index}] Gửi thất bại đến {receiver_email}. Lỗi: {e}")
    
        time.sleep(2)
        
    server.quit()
    print("\n🎉 Hoàn tất gửi email hàng loạt!")
    
if __name__ == "__main__":
    send_bulk_emails()