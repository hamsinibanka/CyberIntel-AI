
from pathlib import Path
from datetime import datetime
import requests

resources = [
    {
        "topic": "Secure Our World",
        "url": "https://www.cisa.gov/secure-our-world",
        "guidance": "Use strong passwords, enable multifactor authentication, recognize phishing and update software."
    },
    {
        "topic": "Ransomware Prevention",
        "url": "https://www.cisa.gov/stopransomware",
        "guidance": "Maintain secure backups, patch systems and prepare an incident response plan."
    },
    {
        "topic": "Cybersecurity Awareness",
        "url": "https://www.cisa.gov/secure-our-world",
        "guidance": "Improve security awareness, protect sensitive information and recognize suspicious messages."
    }
]

documents = []

print("Checking cybersecurity resources...")

for resource in resources:
    try:
        response = requests.get(
            resource["url"],
            timeout=30
        )
        status = str(response.status_code)
    except requests.RequestException:
        status = "Unavailable"

    document = (
        f"Topic: {resource['topic']}\n"
        f"Guidance: {resource['guidance']}\n"
        f"Reference: {resource['url']}\n"
        f"Website status: {status}\n"
        f"Checked: {datetime.now().date()}"
    )

    documents.append(document)
    print(resource["topic"], "-", status)

Path("data").mkdir(exist_ok=True)

Path("data/threat_intelligence.txt").write_text(
    "\n\n".join(documents),
    encoding="utf-8"
)

print("\nTotal records:", len(documents))
print("Cybersecurity reference file created!")
