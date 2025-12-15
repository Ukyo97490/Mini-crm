
from app import CRMApp
from database import init_db

if __name__ == "__main__":
    init_db()
    app = CRMApp()
    app.mainloop()
