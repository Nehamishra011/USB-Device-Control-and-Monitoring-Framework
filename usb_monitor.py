import threading
import time
import win32file
import win32api
import win32con

from database import log_event


def get_drive_type(drive):
    try:
        return win32file.GetDriveType(drive)
    except Exception:
        return None


def get_usb_drives():
    drives = []

    bitmask = win32api.GetLogicalDrives()

    for i in range(26):

        if bitmask & (1 << i):

            drive = f"{chr(65 + i)}:\\"

            if get_drive_type(drive) == win32con.DRIVE_REMOVABLE:
                drives.append(drive)

    return drives


def monitor_usb():
    previous_drives = set(get_usb_drives())

    print("USB monitoring started...")

    while True:

        current_drives = set(get_usb_drives())

        connected = current_drives - previous_drives
        disconnected = previous_drives - current_drives

        for drive in connected:

            print(f"USB Connected: {drive}")

            log_event(
                "CONNECTED",
                "USB Storage Device",
                "REMOVABLE_STORAGE",
                drive
            )

        for drive in disconnected:

            print(f"USB Disconnected: {drive}")

            log_event(
                "DISCONNECTED",
                "USB Storage Device",
                "REMOVABLE_STORAGE",
                drive
            )

        previous_drives = current_drives

        time.sleep(2)


def start_monitor():

    thread = threading.Thread(
        target=monitor_usb,
        daemon=True
    )

    thread.start()