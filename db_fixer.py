from app import db, app
from sqlalchemy import text

with app.app_context():
    try:
        with db.engine.connect() as conn:
            # Bazaga 'trend' ustunini qo'shish buyrug'i
            conn.execute(text("ALTER TABLE student ADD COLUMN trend VARCHAR(255)"))
            conn.commit()
            print("✅ Muvaffaqiyatli: 'trend' ustuni bazaga qo'shildi!")
    except Exception as e:
        print(f"❌ Xatolik yuz berdi: {e}")
        print("Ehtimol, ustun allaqachon mavjud yoki ulanishda xato bor.")
