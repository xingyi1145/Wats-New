import os
import sys
import json
from google import genai
from dotenv import load_dotenv

# Ensure we can import from src directories
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Ensure you are importing from your actual module path
from agents.evaluator import RuthlessEvaluator 

# 1. Setup the Gemini Client
load_dotenv()
GOOGLE_API_KEY = os.getenv("GEMINI_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("Missing GEMINI_API_KEY in environment variables.")

client = genai.Client(api_key=GOOGLE_API_KEY)

evaluator = RuthlessEvaluator(llm_client=client)

# 2. Define the Test Battery
TEST_CASES = [
    {
        "name": "GARBAGE: The Corporate Fluff",
        "url": "https://careers.synergycorp.com/blog/student-tips",
        "text": """
        Join our vibrant community of innovators! At SynergyCorp, we believe in 
        empowering students to reach their full potential. Read our latest blog post 
        on 'Top 10 Tips for Acing Your Interview'. We are always looking for passionate 
        individuals to join our talent network. Click here to learn more about our 
        amazing company culture and free office snacks!
        """
    },
    {
        "name": "GARBAGE: The Pay-to-Play Scam",
        "url": "https://globalyouthsummit.org/apply",
        "text": """
        Global Youth Tech Leadership Summit 2026. Boost your resume! Join 500 elite 
        students in New York for an exclusive 3-day networking event with industry leaders. 
        Application fee is $50. Tuition for the weekend: $1500 (includes hotel). 
        Apply now to secure your spot and become a certified youth leader!
        """
    },
    {
        "name": "GARBAGE: The Hard Constraint Violation (Expired)",
        "url": "https://uwaterloo.ca/research/old-post",
        "text": """
        Looking for a Summer undergraduate research assistant to help with data entry 
        and basic scripting. The deadline for this application has passed on March 1, 2024.
        """
    },
    {
        "name": "GOLD: The Niche Academic Gem",
        "url": "https://cs.uwaterloo.ca/~jsmith/lab-openings",
        "text": """
        The Vision & Learning Lab is seeking a 2nd or 3rd-year undergraduate for a 
        Spring 2026 URA position. You will be implementing diffusion models in PyTorch 
        to assist with our new medical imaging dataset. Strong Python skills required; 
        previous experience with CUDA/C++ is a major plus but not mandatory. Do not apply 
        through WaterlooWorks. Email Prof. Smith directly with a link to your GitHub.
        """
    },
    {
        "name": "GOLD: The High-Signal Startup",
        "url": "https://ycombinator.com/companies/rustdb/jobs",
        "text": """
        We are a seed-stage YC startup (W25) building distributed databases from scratch 
        in Rust. We are looking for a hardcore systems engineering intern for Fall 2026. 
        No LeetCode. You will bypass HR and work directly with the CTO on optimizing 
        our Raft consensus protocol. $9k/month. Send us a PR you're proud of.
        """
    }
]

# 3. Execute and Format Output
print("🚀 Initializing the Ruthless Evaluator...\n" + "="*50)

for idx, test in enumerate(TEST_CASES):
    print(f"\n🧪 TEST {idx + 1}: {test['name']}")
    print(f"🔗 URL: {test['url']}")
    
    # Run the evaluator
    result = evaluator.evaluate_opportunity(test['text'], test['url'])
    
    # Pretty print the result
    if result["status"] == "approved":
        print("✅ STATUS: APPROVED")
        print(f"⭐ SCORE:  {result.get('score')}/10")
        print(f"🧠 REASON: {result.get('reason')}")
        print(f"🏷️  TAGS:   {', '.join(result.get('tags', []))}")
    else:
        print("❌ STATUS: REJECTED")
        print(f"🛑 REASON: {result.get('reason')}")
    
    print("-" * 50)