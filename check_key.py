from google import genai
from google.genai import errors

# Replace with your actual Gemini API key
API_KEY = "YOUR_API_KEY_HERE"

def check_gemini_api_key(api_key):
    print("Checking API Key using the new google-genai SDK...\n")
    
    try:
        # Initialize the client with your API key
        client = genai.Client(api_key=api_key)
        
        # Fetching models to verify the key is valid
        models = list(client.models.list())
        
        print("✅ SUCCESS: Your API key is valid!")
        print(f"Accessible models count: {len(models)}")
        
        # Print the first 3 models to confirm
        print("Some available models:")
        for model in models[:3]:
            print(f" - {model.name}")
            
    except errors.APIError as e:
        # The new SDK wraps authentication/permission errors cleanly here
        print(f"❌ ERROR: API Error. Your API key might be invalid or restricted.")
        print(f"Details: {e.message if hasattr(e, 'message') else e}")
    except Exception as e:
        print(f"❌ ERROR: An unexpected error occurred: {e}")

if __name__ == "__main__":
    if API_KEY == "YOUR_API_KEY_HERE":
        print("Please replace 'YOUR_API_KEY_HERE' with your actual API key before running.")
    else:
        check_gemini_api_key(API_KEY)