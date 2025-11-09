from database import SessionLocal
from models import Mention

def save_mentions(mentions: list):
    db = SessionLocal()
    saved_count = 0
    for m in mentions:
        exists = db.query(Mention).filter_by(platform=m["platform"], post_id=m["post_id"]).first()
        if exists:
            continue
        mention = Mention(**m)
        db.add(mention)
        saved_count += 1
    db.commit()
    db.close()
    return saved_count
