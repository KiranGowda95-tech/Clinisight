import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def summerize_text(text:str)->str:
    prompt=f"Summenrize the following medical abstract:\n\n{text}"

    response=client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role":"system","content":"You are a medical research summerize"},
            {"role":"user","content":prompt}
        ]

    )

    return response.choices[0].message.content.strip()