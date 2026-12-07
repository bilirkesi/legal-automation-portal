import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_udf_text(udf_path: str) -> str:
    with zipfile.ZipFile(udf_path, 'r') as z:
        with z.open('content.xml') as f:
            tree = ET.parse(f)
            root = tree.getroot()
            content_el = root.find('.//content')
            if content_el is not None and content_el.text:
                return content_el.text
            return "\n".join(elem.text.strip() for elem in root.iter() if elem.text and elem.text.strip())

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanim: python udf_reader.py <dosya.udf>")
        sys.exit(1)
    print(extract_udf_text(sys.argv[1]))
