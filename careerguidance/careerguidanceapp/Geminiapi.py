import google.generativeai as genai

# Google Gemini API Key
GOOGLE_API_KEY = 'AIzaSyCkNiXT_JNr8VoWYXc8s2r27XOakZukQeM'

# Configure the Google Gemini API
genai.configure(api_key=GOOGLE_API_KEY)

# Set model variable
model = None
# Find the model that supports content generation
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)
        model = genai.GenerativeModel('gemini-1.5-flash')
        break

def generate_gemini_response(prompt):
    # Add context related to career development and job-related queries
    context_prompt = f"This conversation is about startups, business growth, funding, and entrepreneurship. {prompt}"
    # Generate response using the model
    response = model.generate_content(context_prompt)
    return response.text

# Example user message related to career services
user_message = "What are the best ways to secure funding for a startup?"
gemini_response = generate_gemini_response(user_message)
print(gemini_response)
