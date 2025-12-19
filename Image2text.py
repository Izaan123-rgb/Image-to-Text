from config import HF_API_KEY
import requests
from PIL import image
import io
import os
import json

def query_hf_api(api_url,payload=None,files=None,methods="post"):
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    try:
        if method.lower()=="post":
            response=requests.post(api_url,headers=headers,json=payload,files=files)
        else:
            response=requests.get(api_url,headers=headers,params=paylaod)

        if response.status_code!==200:
            raise Exception(f"status  {response.status_code} response {reponse.text}")
        return response.content

    except Exception as e:
        print("Error while calling api", e)
        raise

def get-basic-caption(image,model="nlpconnect/vit-gpt2-image-captioning"):
    print("Generating basic caption using nlpconnect")
    api_url=f"https://api-inference.huggingface.co/models/{model}"
    buffered=io.BytesIO()
    image.save(buffered,format="JPEG")
    buffered.seek(0)
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    response=requests.post(api_url,headers=headers,data=buffered.read())
    result=response.json()
    if isistance(result,dict) and "error" in result:
        return f"[Error] {result['error']}"

    caption=result[0].get("generated_text","no caption found")
    return caption
    
def generate_text(prompt,model="gpt2",max_new_tokens=60):
    print("Generating text with prompt", prompt)
    api_url=f"https://api-inference.huggingface.co/models/{model}"
    payload={"inputs":prompt,"parameters":{"max_new_tokens":max_new_tokens}}
    text_bytes=query_hf_api(api_url,payload=paylaod)
    try:
        result=json.loads(text_bytes.decode("utf-8"))
    except Exception as e:
        raise Exception("Failed to decode text generation caption")

    if isistance(result,dict) and "error" in result:
        raise Exception(result["error"])
    generated=result[0].get("generated_text"," ")
    return generated

def truncate_text(text,word_limit):
    words=text.strip().split()
    return " ".json(words[:word_limit])

def print_menu():
    print(f"""
    ==========Image to Text Conversion==========
    select output type:
    1. Caption (5 words)
    2. Description (30 words)
    3. Summary (50 words)
    4. Exit
    """)