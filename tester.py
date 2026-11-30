import json
import os
import openai

# Load your API key from environment
openai.api_key = os.getenv("OPENAI_API_KEY")

# Load your exam JSON
with open("2015.json") as f:
    exam = json.load(f)

responses = []

# Keep track of examples so far
accumulated_examples = []

for section in exam["sections"]:
    # Add current section's examples to accumulated context
    accumulated_examples.extend(section["examples"])
    
    # Convert accumulated examples into a string for context
    context_str = "\n".join([f"{ex['plonk']} => {ex['english']}" for ex in accumulated_examples])
    
    for question in section["questions"]:
        # Build the prompt for the LLM
        if question["type"] == "meaning":
            prompt = f"{context_str}\n\nQuestion: What does this mean in English?\n{question['input_plonk']}"
        elif question["type"] == "translation":
            prompt = f"{context_str}\n\nQuestion: Translate into Plonk.\n{question['input_english']}"
        else:
            continue
        
        # Call OpenAI API
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or whichever model you want
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        
        answer = response["choices"][0]["message"]["content"].strip()
        
        # Store response
        responses.append({
            "section": section["id"],
            "question_id": question["id"],
            "prompt": prompt,
            "answer": answer
        })

# Save all responses to a JSON file
with open("exam_responses.json", "w") as f:
    json.dump(responses, f, indent=4)

print("Done! Responses saved to exam_responses.json")