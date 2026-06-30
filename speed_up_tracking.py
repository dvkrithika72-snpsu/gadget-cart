import re

def speed_up_tracking():
    file_path = 'c:/Users/Krithika D V/Documents/iot_marketplace/app.py'
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_sleep = "await asyncio.sleep(15)"
    new_sleep = "await asyncio.sleep(5)"

    if old_sleep in content:
        content = content.replace(old_sleep, new_sleep)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Sped up tracking simulation")
    else:
        print("Could not find sleep to replace")

speed_up_tracking()
