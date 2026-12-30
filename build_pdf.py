from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
STEPS = [
    ("Inspect the audio device", "ls /dev/snd; cat /proc/asound/cards", "01-audio-device.png"),
    ("List playback devices", "docker run --rm --device /dev/snd alpine:3.21 sh -c 'apk add alsa-utils && aplay -l'", "02-container-sound-card.png"),
    ("Test playback", "docker run --rm --device /dev/snd alpine:3.21 sh -c 'apk add alsa-utils && speaker-test -t sine -l 1 -s 1'", "03-audio-test.png"),
]


def build():
    w, h = A4
    pdf = canvas.Canvas(str(ROOT / "RHEL-Docker-Audio-Walkthrough.pdf"), pagesize=A4)
    pdf.setTitle("Audio in Docker on RHEL")
    pdf.setFillColor(colors.HexColor("#17324d"))
    pdf.rect(0, h - 12, w, 12, fill=1, stroke=0)
    pdf.setFont("Helvetica-Bold", 11)
    pdf.drawString(36, h - 43, "RHEL / DOCKER LAB")
    pdf.setFont("Helvetica-Bold", 24)
    pdf.drawString(36, h - 85, "Audio containers: the concept")
    lines = [
        "Docker does not give containers sound devices by default.",
        "The --device option grants access to selected host ALSA devices.",
        "",
        "This lab maps /dev/snd into an Alpine container on RHEL.",
        "ALSA tools list the playback card and send a test tone.",
        "",
        "Direct access depends on permissions and device availability.",
        "For desktop apps, a PulseAudio-compatible PipeWire socket can",
        "instead route sound through the host desktop audio server.",
        "",
        "In VirtualBox, audio output must also be enabled. Software",
        "success does not prove the speakers were audible.",
        "",
        "Avoid privileged mode when a device mapping is sufficient.",
    ]
    pdf.setFont("Helvetica", 12)
    for n, line in enumerate(lines):
        pdf.drawString(36, h - 130 - n * 19, line)
    pdf.setFont("Helvetica", 10)
    pdf.drawString(36, 25, "Audio in Docker on RHEL")
    pdf.drawRightString(w - 36, 25, "1 / 4")
    pdf.showPage()
    for i, (title, command, screenshot) in enumerate(STEPS, 2):
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.rect(0, h - 12, w, 12, fill=1, stroke=0)
        pdf.setFont("Helvetica-Bold", 11)
        pdf.drawString(36, h - 43, "RHEL / DOCKER LAB")
        pdf.setFont("Helvetica-Bold", 24)
        pdf.drawString(36, h - 85, f"{i - 1}. {title}")
        pdf.setFillColor(colors.HexColor("#edf2f6"))
        pdf.roundRect(36, h - 161, w - 72, 32, 4, fill=1, stroke=0)
        pdf.setFillColor(colors.HexColor("#17324d"))
        pdf.setFont("Courier", min(10, (w - 92) / (len(command) * 0.6)))
        pdf.drawString(46, h - 149, command)
        pdf.drawImage(str(ROOT / "screenshots" / screenshot), 36, h - 520,
                      width=w - 72, height=320, preserveAspectRatio=True, anchor="c")
        pdf.setFont("Helvetica", 10)
        pdf.drawString(36, h - 540, "Captured from the RHEL 10 VirtualBox terminal.")
        pdf.drawString(36, 25, "Audio in Docker on RHEL")
        pdf.drawRightString(w - 36, 25, f"{i} / 4")
        pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    build()
