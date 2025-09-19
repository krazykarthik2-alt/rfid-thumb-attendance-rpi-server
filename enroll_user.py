import sqlite3
from mfrc522 import SimpleMFRC522
from pyfingerprint.pyfingerprint import PyFingerprint

DB_FILE = "attendance.db"

def enroll_user():
    # Step 1: RFID Scan
    reader = SimpleMFRC522()
    print("Scan new student RFID card...")
    uid, _ = reader.read()
    uid = str(uid)
    print("RFID UID:", uid)

    # Step 2: Student name
    name = input("Enter student name: ")

    # Step 3: Fingerprint Enrollment
    f = PyFingerprint('/dev/ttyUSB0', 57600, 0xFFFFFFFF, 0x00000000)
    if not f.verifyPassword():
        raise Exception("Fingerprint sensor not ready")

    print("Place finger...")
    while not f.readImage():
        pass
    f.convertImage(0x01)

    # Check duplicates
    result = f.searchTemplate()
    if result[0] >= 0:
        print("Fingerprint already exists at position", result[0])
        return

    print("Remove finger...")
    while f.readImage():
        pass

    print("Place same finger again...")
    while not f.readImage():
        pass
    f.convertImage(0x02)

    if f.compareCharacteristics() == 0:
        raise Exception("Fingerprints did not match")

    positionNumber = f.storeTemplate()
    print("Stored at position:", positionNumber)

    # Step 4: Save to DB
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("INSERT INTO users (rfid_uid, name, fingerprint_id) VALUES (?, ?, ?)", 
                (uid, name, positionNumber))
    conn.commit()
    conn.close()
    print(f"✅ Enrolled {name} with RFID {uid} and FP ID {positionNumber}")

if __name__ == "__main__":
    enroll_user()
