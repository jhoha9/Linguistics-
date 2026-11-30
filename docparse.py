from docx import Document 
import re 
doc = Document("mlat-2015.docx")
paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
data = {"preamble": "", "sections": []}
match = paragraphs.re.split("^\(([a-z])\)")
data["preamble"] = doc.paragraphs
current = None
meaning = "Give the meaning of"
translate = "Translate into Plonk:"
for para in paragraphs:
    match = re.match(r'^\(([a-z])\)', para)
    if match:
        if current != None:
            data["sections"].append(current)
        current = {
            "id": match.group(1),
            "examples": [],
            "questions": [],
        }
    else:
        if current == None:
            data["preamble"] += para
            continue
        elif para.find(meaning) != -1:
            current["questions"].append(para[para.find(meaning):para.find("")])
        elif para.find(translate) != -1:
            current["questions"].append(para[para.find(translate):para.find("_")])

