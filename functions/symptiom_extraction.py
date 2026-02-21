import re #regular expression
"""Extracting symptioms by using below function"""
def extract_symptioms(text:str)->list[str]:
    symptoms=re.findall(r"\b(headache|fever|nausea|fatigue|pain)\b",text.lower())
    return list(set(symptoms))

# text="Im having back pain and having fever too"

# symptoms=extract_symptioms(text)

# print(symptoms)