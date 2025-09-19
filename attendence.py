import sqlite3, datetime, os, time
from mfrc522 import SimpleMFRC522
from pyfingerprint.pyfingerprint import PyFingerprint
import cv2

DB_FILE = "attendance.db"
PHOTO_DIR = "static/photos"

def log_event(user_id, status, name):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if not os.path.exists(PHOTO_DIR):
        os.makedirs(PHOTO_DIR)

    # Take photo
    cam = cv2.VideoCapture(0)
    time.sleep(2)  # give camera time to focus
    ret, frame = cam.read()
    photo_path = f"{PHOTO_DIR}/{name}_{timestamp.replace(':','-')}.jpg"
    if ret:
        cv2.imwrite(photo_path, frame)
    cam.release()

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("INSERT INTO logs (user_id, timestamp, status, photo_path) VALUES (?, ?, ?, ?)",
                (user_id, timestamp, status, photo_path))
    conn.commit()
    conn.close()
    print(f"📸 Logged {name} {status} at {timestamp}")

def verify_flow():
    # Init devices
    reader = SimpleMFRC522()
    f = PyFingerprint('/dev/ttyUSB0', 57600, 0xFFFFFFFF, 0x00000000)
    if not f.verifyPassword():
        raise Exception("Fingerprint sensor error")

    while True:
        print("Scan RFID card...")
        uid, _ = reader.read()
        uid = str(uid)

        # Lookup user
        conn = sqlite3.connect(DB_FILE)
        cur = conn.cursor()
        cur.execute("SELECT id, name, fingerprint_id FROM users WHERE rfid_uid = ?", (uid,))
        user = cur.fetchone()
        conn.close()

        if not user:
            print("❌ Unknown RFID. Access Denied.")
            continue

        user_id, name, fp_id = user
        print(f"Welcome {name}, now place your finger...")

        # Try twice
        attempts = 2
        success = False
        while attempts > 0:
            while not f.readImage():
                pass
            f.convertImage(0x01)
            result = f.searchTemplate()
            if result[0] == fp_id:
                print("✅ Fingerprint Verified")
                success = True
                break
            else:
                print("❌ Fingerprint mismatch. Try again.")
                attempts -= 1

        if not success:
            log_event(user_id, "Denied", name)
            print("🚫 Access Denied for", name)
        else:
            log_event(user_id, "Success", name)
            print("🔓 Access Granted for", name)

if __name__ == "__main__":
    verify_flow()
