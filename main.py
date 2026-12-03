import os
import urllib.request
import urllib.error
import json

def prepare_request(user_text):
    # Remove whitespace from the beginning and end
    cleaned_text = user_text.strip()
    
    # Raise ValueError if the cleaned question is empty
    if not cleaned_text:
        raise ValueError("Question cannot be empty")
    
    # Return the intermediate representation
   
    return {
        "instruction": "You are a helpful assistant. Please provide a beginner-friendly explanation.",
        "user_message": cleaned_text
    }

def get_model_name():
    model_name = os.getenv("AGENT_MODEL")

    if model_name is None:
        raise ValueError("AGENT_MODEL environment variable is not set")
    model_name = model_name.strip()

    if not model_name:
        raise ValueError("AGENT_MODEL environment variable is not set or is empty")
    
    return model_name


def build_model_request(user_text):
    model_name = get_model_name()
    request_data = prepare_request(user_text)
    return {
        "model": model_name,
        **request_data
    }

def to_ollama_payload(model_request):
    return {
        "model": model_request["model"],
        "messages": [
            {
                "role": "system",
                "content": model_request["instruction"]
            },
            {
                "role": "user",
                "content": model_request["user_message"]
            }
        ],
        "stream": False
    }

def send_to_ollama(ollama_payload):
    encoded_payload = json.dumps(ollama_payload).encode('utf-8')
    url= "http://localhost:11434/api/chat"
    req = urllib.request.Request(url, data=encoded_payload, headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=120) as response:
        response_data = response.read()
        response_decode_data = json.loads(response_data.decode('utf-8'))
        return response_decode_data["message"]["content"]


if __name__ == "__main__":
    user_input = input("Please enter your question: ")
    try:
        model_request = build_model_request(user_input)
        ollama_payload = to_ollama_payload(model_request)
        response = send_to_ollama(ollama_payload)
        print("Response from Ollama:", response)
        

    except ValueError as e:
        print("Error:", e)

    except urllib.error.URLError as e:
        print("Error: Request to Ollama failed. Please ensure the Ollama server is running and accessible.")
        print("Details:", e)
        