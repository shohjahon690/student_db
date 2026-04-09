from app import db, app
from sqlalchemy import text

with app.app_context():
    try:
        with db.engine.connect() as conn:
            # Ma'lumotlarga tegmagan holda yangi ustunni qo'shish
            conn.execute(text("ALTER TABLE student ADD COLUMN created_date DATE DEFAULT CURRENT_DATE"))
            conn.commit()
            print("Muvaffaqiyatli: 'created_date' ustuni bazaga qo'shildi!")
    except Exception as e:
        print(f"Xatolik yuz berdi: {e}")