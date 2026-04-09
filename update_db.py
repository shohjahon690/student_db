from app import db, app
from sqlalchemy import text

with app.app_context():
    try:
        with db.engine.connect() as conn:
            # Bu buyruq faqat yangi ustun qo'shadi, bor ma'lumot o'chmaydi
            conn.execute(text("ALTER TABLE student ADD COLUMN created_date DATE DEFAULT CURRENT_DATE"))
            conn.commit()
            print("Ma'lumotlar saqlandi va yangi ustun qo'shildi!")
    except Exception as e:
        # Agar ustun allaqachon bor bo'lsa, xato berishi mumkin, bu qo'rqinchli emas
        print(f"Xatolik (balki ustun bordir): {e}")
