import os
import csv
import json
from google import genai
from google.genai import types

# 1. PASTE YOUR API KEY HERE
MY_API_KEY = "YOUR_API_KEY_HERE"

client = genai.Client(api_key=MY_API_KEY)

def load_inventory(csv_file_path):
    if not os.path.exists(csv_file_path):
        print(f"❌ Error: Could not find inventory at {csv_file_path}")
        return []
    
    inventory_list = []
    with open(csv_file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            inventory_list.append(row)
    return inventory_list

def search_smart_assistant(user_vibe_query, inventory):
    # Convert the CSV inventory rows into a clean string layout for the prompt
    inventory_string = ""
    for item in inventory:
        inventory_string += f"ID: {item['product_id']} | Name: {item['product_name']} | Tags: {item['style_tags']} | Price: ${item['price']}\n"

    prompt = f"""
    You are an elite, modern e-commerce personal stylist and shopping assistant. 
    A customer is looking for items that match this specific style or vibe:
    "{user_vibe_query}"

    Here is our current store inventory:
    {inventory_string}

    Analyze the customer's request and match it with the best items from the inventory. 
    Provide your final styling curation strictly in the following JSON format structure:
    {{
        "matched_product_ids": ["List of product_ids that match the request"],
        "curated_look_title": "A catchy, aesthetic title for this curated outfit/vibe",
        "stylist_notes": "A professional explanation of why these items work together perfectly for the customer's requested vibe"
    }}
    """

    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.3
            ),
        )
        print("\n✨ Stylist Recommendation:")
        print(response.text)
        
    except Exception as e:
        print(f"⚠️ Assistant error: {e}")

if __name__ == "__main__":
    # Load inventory once at the start
    store_inventory = load_inventory("inventory.csv")
    
    if store_inventory:
        print("========================================================")
        print("🛍️  Welcome to the AI Personal Stylist Interactive Terminal!")
        print("========================================================")
        print("Type in any style, vibe, or occasion (e.g., 'dark academia', 'rainy day utility').")
        print("Type 'exit' or 'quit' to close the assistant.\n")
        
        # This loop keeps the terminal open and listening for your input
        while True:
            user_input = input("✨ Describe your vibe: ")
            
            # Check if the user wants to leave
            if user_input.lower() in ['exit', 'quit']:
                print("\n👋 Goodbye! Stay stylish!")
                break
                
            if not user_input.strip():
                continue
                
            print("-" * 60)
            search_smart_assistant(user_input, store_inventory)
            print("-" * 60)