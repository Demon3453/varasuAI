from groq import Groq
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv('GROQ_API_KEY'))

class VarasuAgent:
    def __init__(self):
        self.model = "llama-3.3-70b-versatile"
        self.conversation_history = []

    def analyze_inheritance(self, data):
        prompt = f"""
You are VarasuAI, an expert Indian inheritance law agent. Analyze this family situation and provide a complete inheritance analysis.

Family Details:
- Deceased Name: {data.get('deceased_name')}
- State: {data.get('state')}
- Religion: {data.get('religion')}
- Property Type: {data.get('property_type')}
- Property Value (approx): {data.get('property_value')}
- Will exists: {data.get('has_will')}
- Family Members: {data.get('family_members')}
- Dispute Description: {data.get('dispute')}

You must respond ONLY with a valid JSON object, no markdown, no backticks, no explanation. Just raw JSON like this:
{{
    "applicable_law": "Name of applicable law",
    "law_explanation": "Simple 2 line explanation of the law",
    "shares": [
        {{"name": "Person name", "relation": "relation to deceased", "share_percentage": 25, "legal_basis": "Section X of Y Act"}}
    ],
    "dispute_analysis": "Clear neutral analysis of the dispute and who is legally correct",
    "documents_needed": [
        {{"document": "Document name", "priority": "urgent", "purpose": "why needed"}}
    ],
    "next_steps": [
        {{"step": 1, "action": "What to do", "where": "Which office/website", "bring": "What documents to bring"}}
    ],
    "key_insight": "One powerful insight that resolves the core confusion in this case"
}}
"""
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are VarasuAI, an expert Indian inheritance law agent. Always respond with raw JSON only. No markdown, no backticks, no extra text."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=2000
        )
        
        text = response.choices[0].message.content.strip()
        
        # Clean up just in case
        if text.startswith('```json'):
            text = text[7:]
        if text.startswith('```'):
            text = text[3:]
        if text.endswith('```'):
            text = text[:-3]
        
        try:
            result = json.loads(text.strip())
            return {'success': True, 'data': result}
        except Exception as e:
            return {'success': False, 'error': str(e), 'raw': text}

    def chat(self, message, context):
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        messages = [
            {
                "role": "system", 
                "content": f"""You are VarasuAI, a friendly expert Indian inheritance law assistant. 
Help families understand their legal rights regarding property inheritance.
Always be neutral, clear, and cite specific laws when possible.
Current case context: {json.dumps(context)}
Answer in simple English. Be concise but helpful."""
            }
        ] + self.conversation_history
        
        response = client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.5,
            max_tokens=500
        )
        
        reply = response.choices[0].message.content.strip()
        
        self.conversation_history.append({
            "role": "assistant",
            "content": reply
        })
        
        return reply