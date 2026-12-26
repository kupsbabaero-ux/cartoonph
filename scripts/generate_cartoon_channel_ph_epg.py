import datetime
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "cartoon-channel-ph"
CHANNEL_NAME = "Cartoon Channel PH"
CHANNEL_ICON = "https://example.com/cartoon-channel-ph.png"  # optional

TIMEZONE_OFFSET = "+0800"  # PHT (UTC+8)

# 12-hour schedule format (start_hour_24, duration_hours, title)
DAILY_SCHEDULE = [
    (0, 1, "Cartoon Channel PH"),
    (1, 1, "Cartoon Channel PH"),
    (2, 1, "Cartoon Channel PH"),
    (3, 1, "Cartoon Channel PH"),
    (4, 1, "Cartoon Channel PH"),
    (5, 1, "Cartoon Channel PH"),
    (6, 1, "Cartoon Channel PH"),
    (7, 1, "Cartoon Channel PH"),
    (8, 1, "Cartoon Channel PH"),
    (9, 1, "Cartoon Channel PH"),
    (10, 1, "Cartoon Channel PH"),
    (11, 1, "Cartoon Channel PH"),
    (12, 1, "Cartoon Channel PH"),
    (13, 1, "Cartoon Channel PH"),
    (14, 1, "Cartoon Channel PH"),
    (15, 1, "Cartoon Channel PH"),
    (16, 1, "Cartoon Channel PH"),
    (17, 1, "Cartoon Channel PH"),
    (18, 1, "Cartoon Channel PH"),
    (19, 1, "Cartoon Channel PH"),
    (20, 1, "Cartoon Channel PH"),
    (21, 1, "Cartoon Channel PH"),
    (22, 1, "Cartoon Channel PH"),
    (23, 1, "Cartoon Channel PH"),
]


def fmt_xmltv(dt: datetime.datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S") + f" {TIMEZONE_OFFSET}"


def main() -> None:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now_local = datetime.datetime.now(tz)
    day_start = now_local.replace(hour=0, minute=0, second=0, microsecond=0)

    tv = ET.Element("tv", attrib={"generator-info-name": "cartoon-channel-ph-epg-action"})

    ch = ET.SubElement(tv, "channel", attrib={"id": CHANNEL_ID})
    display = ET.SubElement(ch, "display-name")
    display.text = CHANNEL_NAME
    icon = ET.SubElement(ch, "icon", attrib={"src": CHANNEL_ICON})
    icon.attrib["width"] = "512"

    for start_hour, duration_hours, title_text in DAILY_SCHEDULE:
        start_dt = day_start + datetime.timedelta(hours=start_hour)
        stop_dt = start_dt + datetime.timedelta(hours=duration_hours)

        prog = ET.SubElement(
            tv,
            "programme",
            attrib={
                "start": fmt_xmltv(start_dt),
                "stop": fmt_xmltv(stop_dt),
                "channel": CHANNEL_ID,
            },
        )
        title = ET.SubElement(prog, "title", attrib={"lang": "en"})
        title.text = title_text

    out_path = Path("epg/cartoon-channel-ph.xml")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    tree = ET.ElementTree(tv)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
