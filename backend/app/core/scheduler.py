from apscheduler.schedulers.background import BackgroundScheduler
from datetime import date, timedelta
from app.core.database import SessionLocal
from app.models.inventory import InventoryItem


def check_expiring_items() : 

    # This function will work every 00.00 +IST and will check risky items.

    print("Scheduler working well.")

    # Background tasks can't work directly the connection betweek FastAPI and Database so that we are creating a local session
    db = SessionLocal()

    try : 

        target_date = date.today() + timedelta(days=3)
        risk_items = db.query(InventoryItem).filter(InventoryItem.expiration_date <= target_date).all()

        if risk_items : 

            print(f"{len(risk_items)} risky products were found.")
            
            for item in risk_items : 
                print(f"- {item.name} (EXD : {item.expiration_date})")


            # TODO : I will create a notification sender to flutter.

        else : 
            print("Everthing is normal for now!. Scheduler is going to OFF!")

    finally : 
        db.close() # We must close database after every operation 

def start_scheduler() :
    scheduler = BackgroundScheduler()

    # We will set it to 00.00 

    scheduler.add_job(check_expiring_items, 'cron', hour = 0, minute = 0)
    scheduler.start()