# Attendance System

This project is a hardware-integrated attendance system using RFID cards and fingerprint authentication. It logs attendance events with photos and provides a web dashboard for viewing logs.

## Tech Stack

- **Python 3**
- **Flask** (web dashboard)
- **SQLite** (database)
- **OpenCV** (`opencv-python`, for webcam photo capture)
- **mfrc522** (RFID reader)
- **pyfingerprint** (fingerprint sensor)

## Hardware Requirements

- MFRC522 RFID reader
- Fingerprint sensor (compatible with `pyfingerprint`)
- Webcam (for photo capture)

## Setup

1. **Clone the repository**

   ```sh
   git clone <repository-url>
   cd attendence
   ```

2. **(Optional) Create a virtual environment**

   ```sh
   python -m venv venv
   # On Linux/macOS:
   source venv/bin/activate
   # On Windows:
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

## Database Initialization

Initialize the SQLite database and create the required tables:

```sh
python database.py
```

This will create `attendance.db` with the necessary tables.

## Usage

### 1. Enroll a New User

Run the enrollment script and follow the prompts to scan an RFID card, enter the user's name, and enroll their fingerprint:

```sh
python enroll_user.py
```

### 2. Start Attendance Logging

Run the attendance script to begin logging attendance events. Users will scan their RFID card and fingerprint, and a photo will be taken:

```sh
python attendence.py
```

### 3. View Attendance Logs

Start the Flask web server to view the latest attendance logs in your browser:

```sh
python app.py
```

Then open [http://localhost:5000](http://localhost:5000) in your browser.

## Notes

- Photos are saved in the `static/photos` directory.
- Update `requirements.txt` if you add new dependencies.
- Ensure your hardware is connected and accessible at the correct device paths (e.g., `/dev/ttyUSB0` for the fingerprint sensor).
- For troubleshooting, refer to code comments and hardware documentation.
