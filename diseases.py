import requests
import xml.etree.ElementTree as ET
import re

def clean_html(text):
    # remove all HTML tags
    clean = re.sub('<.*?>', '', text)
    return clean

def get_disease_info(disease_name):
    try:
        url = f"https://wsearch.nlm.nih.gov/ws/query?db=healthTopics&term={disease_name}"

        response = requests.get(url)

        if response.status_code != 200:
            return None

        root = ET.fromstring(response.content)

        document = root.find(".//document")

        if document is None:
            return None

        title = ""
        summary = ""

        for content in document.findall("content"):
            if content.attrib.get("name") == "title":
                title = clean_html(content.text if content.text else "")
            if content.attrib.get("name") == "FullSummary":
                summary = clean_html(content.text if content.text else "")

        return {
            "name": title if title else disease_name,
            "summary": summary if summary else "No description available"
        }

    except:
        return None