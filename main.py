# Extract all saved WiFi passwords from Windows
# No pip install required

import subprocess
import re
import json


def get_wifi_passwords():
    wifi_list = []

    print("=" * 50)
    print("📶 Windows WiFi Password Extractor")
    print("=" * 50)

    # Get all WiFi profiles
    result = subprocess.run(
        ["netsh", "wlan", "show", "profiles"],
        capture_output=True,
        text=True
    )

    profile_names = re.findall(r"All User Profile\s*:\s*(.*)", result.stdout)

    for name in profile_names:
        name = name.strip()

        try:
            result = subprocess.run(
                ["netsh", "wlan", "show", "profile", name, "key=clear"],
                capture_output=True,
                text=True
            )

            # Extract password
            password_match = re.search(r"Key Content\s*:\s*(.*)", result.stdout)
            password = password_match.group(1).strip() if password_match else "N/A"

            # Extract security type
            security_match = re.search(r"Authentication\s*:\s*(.*)", result.stdout)
            security = security_match.group(1).strip() if security_match else "Unknown"

            wifi_list.append({
                "name": name,
                "password": password,
                "security": security
            })

            status = "🔓" if password != "N/A" else "🔒"
            print(f"\n{status} Network: {name}")
            print(f"   🔑 Password: {password}")
            print(f"   🛡️ Security: {security}")

        except Exception:
            print(f"❌ Error reading: {name}")

    print("\n" + "=" * 50)
    print(f"📊 Total networks found: {len(wifi_list)}")

    # Save to file
    with open("wifi_passwords.json", "w") as f:
        json.dump(wifi_list, f, indent=2)

    print("💾 Saved to wifi_passwords.json")

    return wifi_list


# Run
get_wifi_passwords()
