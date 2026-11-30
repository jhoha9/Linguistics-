import json

# 1. Your multi-line Dobla text
text = """
sepab cuvuhe The girl is talking
qaknilt postola The postman is waiting
sedalq dreqele The actress is leaving
qapab nabaza The rooster is talking
igrak plazayi The door creaks
sekniltit nabazaze The hens are waiting
iterbeb namakaki The letters are burning
sebnurt postole The postwoman comes
qatlab dreqela The actor is crying
qaplintit cuvuhuha The boys are shivering

qatlabab guntulula The waiters are crying
sebeknilt dreqele The actress was waiting
postolaq iqataq namaki The postman sees the letter
cuvuhes ibendes gadapi The girl is reading the book
nabazazes qaknides cuvuha The hens are watching the boy
cuvuhuhes qabelubes postola The girls heard the postman
postoles selububes guntulule The postwoman hears the waitresses
cuvuhaq ibeguntutaq gadapapi The boy wrote the books

cuvuhaq iknidaq terbynamaki The boy watches the burning letter
dreqeles ibeblutes grakyplazayi The actress opened the creaking door
plintycuvuhuhes ibebendedes gadapapi The shivering girls were reading the books
kniltynabazazaq qabeqatataq tlabyguntulula The waiting roosters saw the crying waiters
postolaq ipurlaq cuvuhaz guntazynamaki The postman likes the letter that the boy writes
cuvuhuhes qalububes dreqelelez knidezynabazaza The girls hear the roosters that the actress watches.
dalqyguntulaq sebeqataq vobokaz qredazycuvuhe The leaving waiter saw the girl that the bull is licking
vobokez purlezypostololes ibebendes cuvuhuhaz guntazygadapi The postwomen that the cow likes was reading the book the boys wrote
"""

# 2. Split into individual lines
lines = text.strip().splitlines()

# 3. Parser function
def parser(lines):
    questions = []
    for l in lines:
        # Find the start of English sentence ("The" or "Does")
        idx = l.find("The")
        if idx == -1:
            idx = l.find("Does")
        if idx != -1:
            dobla = l[:idx].strip()
            english = l[idx:].strip()
            questions.append({"dobla": dobla, "english": english})
    return questions

# 4. Parse the lines
parsed = parser(lines)

# 5. Wrap in a dictionary if you want a key
data = {"examples": parsed}

# 6. Write to a proper JSON file
with open("dobla_parsed.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ Parsing complete! JSON saved as dobla_parsed.json")

