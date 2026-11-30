from huggingface_hub import InferenceClient
import json 
client = InferenceClient()


# Your LAT JSON structure
lat_data = {
  "preamble": "The following questions are based on an invented language called Plonk. Plonk differs from English in not having definite or indefinite articles (the and a), and in not differentiating simple and progressive tenses (is going = goes, was leaving = left); it does, however, have fixed word order. Try to work out the meaning of the sentences, individual words, and their components by reading them carefully and considering the differences between similar forms. The exercises are built up gradually, so it is best to do them in order.",
  "sections": [
    {
      "id": "a",
      "examples": [
                    {
            "plonk": "sepab cuvuhe",
            "english": "The girl is talking"
            },
            {
            "plonk": "qaknilt postola",
            "english": "The postman is waiting"
            },
            {
            "plonk": "sedalq dreqele",
            "english": "The actress is leaving"
            },
            {
            "plonk": "qapab nabaza",
            "english": "The rooster is talking"
            },
            {
            "plonk": "igrak plazayi",
            "english": "The door creaks"
            },
            {
            "plonk": "sekniltit nabazaze",
            "english": "The hens are waiting"
            },
            {
            "plonk": "iterbeb namakaki",
            "english": "The letters are burning"
            },
            {
            "plonk": "sebnurt postole",
            "english": "The postwoman comes"
            },
            {
            "plonk": "qatlab dreqela",
            "english": "The actor is crying"
            },
            {
            "plonk": "qaplintit cuvuhuha",
            "english": "The boys are shivering"
            }
      ],
      "questions": [
        {
          "id": "a1",
          "type": "meaning",
          "input_plonk": "qadalq cuvuha"
        },
        {
            "id": "a2",
            "type": "meaning",
            "input_plonk": "sepabab postolole"
        },
        {
          "id": "a3",
          "type": "translation",
          "input_english": "The roosters are coming."
        },
        {
            "id": "a4",
            "type": "translation",
            "input_english": "The door is burning."
        }
      ]
    },
    { "id": "b",
        "examples": [
        {
        "plonk": "qatlabab guntulula",
        "english": "The waiters are crying"
        },
        {
      "plonk": "sebeknilt dreqele",
      "english": "The actress was waiting"
        },
        {
      "plonk": "postolaq iqataq namaki",
      "english": "The postman sees the letter"
        },
        {
      "plonk": "cuvuhes ibendes gadapi",
      "english": "The girl is reading the book"
        },
        {
      "plonk": "nabazazes qaknides cuvuha",
      "english": "The hens are watching the boy"
        },
        {
      "plonk": "cuvuhuhes qabelubes postola",
      "english": "The girls heard the postman"
        },
        {
      "plonk": "postoles selububes guntulule",
      "english": "The postwoman hears the waitresses"
        },
        {
      "plonk": "cuvuhaq ibeguntutaq gadapapi",
      "english": "The boy wrote the books" 
        }
        ],
        "questions": [
        {
          "id": "b1",
          "type": "meaning",
          "input_plonk": "guntules qabeqatates cuvuhuha"
        },
        {
            "id": "b2",
            "type": "meaning",
            "input_plonk": "dreqelelaq ilubaq plazayi"
        },
        {
          "id": "b3",
          "type": "translation",
          "input_english": "The boy watched the hens"
        },
        {
            "id": "b4",
            "type": "translation",
            "input_english": "The waitresses saw the letters"
        }
        ]
    },
    {
        "id": "c",
        "examples": [
        {
        "plonk": "cuvuhaq iknidaq terbynamaki",
        "english": "The boy watches the burning letter"
        },
        {
        "plonk": "dreqeles ibeblutes grakyplazayi",
        "english": "The actress opened the creaking door"
        },
        {
        "plonk": "plintycuvuhuhes ibebendedes gadapapi",
        "english": "The shivering girls were reading the books"
        },
        {
        "plonk": "kniltynabazazaq qabeqatataq tlabyguntulula",
        "english": "The waiting roosters saw the crying waiters"
        },
        {
        "plonk": "postolaq ipurlaq cuvuhaz guntazynamaki",
        "english": "The postman likes the letter that the boy writes"
        },
        {
        "plonk": "cuvuhuhes qalububes dreqelelez knidezynabazaza",
        "english": "The girls hear the roosters that the actress watches."
        },
        {
        "plonk": "dalqyguntulaq sebeqataq vobokaz qredazycuvuhe",
        "english": "The leaving waiter saw the girl that the bull is licking"
        },
        {
        "plonk": "vobokez purlezypostololes ibebendes cuvuhuhaz guntazygadapi",
        "english": "The postwomen that the cow likes was reading the book the boys wrote"
        }
        ],
        "questions": [
            {
          "id": "c1",
          "type": "meaning",
          "input_plonk": "bnurtyvobokokes sebeqredes pabyguntule"
        },
        {
            "id": "c2",
            "type": "meaning",
            "input_plonk": "kniltydreqelelaq iqataq cuvuhuhez guntezynamaki"
        },
        {
          "id": "c3",
          "type": "translation",
          "input_english": "The hens that the boys see liked the burning door"
        },
        {
            "id": "c4",
            "type": "translation",
            "input_english": "The postman wrote the letter that the shivering actresses are opening"
        }
        ]
    }
  ]
}

results = []
all_examples = []  # cumulative list of examples

for section in lat_data["sections"]:
    # Add this section's examples to cumulative examples
    all_examples.extend(section["examples"])
    
    for q in section["questions"]:
        # Build prompt
        prompt_parts = [lat_data["preamble"] + "\n\n"]
        for ex in all_examples:
            prompt_parts.append(f"Plonk: {ex['plonk']}\nEnglish: {ex['english']}\n")
        
        # Add current question
        if q["type"] == "meaning":
            prompt_parts.append(f"\nQuestion: Give the meaning of '{q['input_plonk']}'. "
                                f"Write only the English translation as your final answer, with limited explanations.\nAnswer:")
        else:  # translation
            prompt_parts.append(f"\nQuestion: Translate into Plonk: '{q['input_english']}'. "
                                f"Write only the English translation as your final answer, with limited explanations.\nAnswer:")
        
        prompt = "\n".join(prompt_parts)
        
        # Generate model response
        completion = client.chat.completions.create(
            model = "deepseek-ai/DeepSeek-V3",
            messages = [
                {"role": "user",
                "content": prompt,}
            ],
        )
        answer = completion.choices[0].message["content"]
        
        results.append({
            "section": section["id"],
            "question_id": q["id"],
            "prompt": prompt,
            "model_answer": answer
        })

# Example: print results
for r in results:
    print(r["question_id"], r["model_answer"])

with open("deepseek_results.json", "w") as f:
    json.dump(results, f, indent = 2)
print("I've given it my best one shot")