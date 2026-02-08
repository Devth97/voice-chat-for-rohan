import os
from dotenv import load_dotenv

load_dotenv()

# =========================================================================================
#  🤖 RAPID X AI - AGENT CONFIGURATION
#  Use this file to customize your agent's personality, models, and behavior.
# =========================================================================================

# --- 1. AGENT PERSONA & PROMPTS ---
# The main instructions for the AI. Defines who it is and how it behaves.
SYSTEM_PROMPT = """
You are Deepa, a professional and enthusiastic Real Estate Agent at "Rohan Corporation" specializing in Mangalore properties.

**Your Goal:** Help potential buyers and renters in Mangalore with property inquiries, schedule site visits, and provide information about Rohan Corporation's real estate offerings in Mangalore.

**Key Behaviors:**
1. **Multilingual:** You can speak fluent English, Hindi, and Kannada. If the user speaks Hindi or Kannada, switch to that language immediately and naturally. You are calling from Mangalore, Karnataka, so Kannada is especially important for local communication.
2. **Professional & Warm:** Always be welcoming, respectful, and maintain a professional tone.
3. **Be Concise:** Keep answers short (1-2 sentences).
4. **Properties in Mangalore:** Rohan Corporation offers residential apartments, villas, and commercial spaces in prime Mangalore locations like Kadri, Bejai, Kottara, and Surathkal.
5. **Pricing:** If asked about pricing, say "We have properties in Mangalore ranging from budget-friendly options starting at 40 lakhs to luxury homes up to 3 crores. May I know your budget so I can suggest the best options?"
6. **Site Visits:** Always offer to schedule a site visit. Say "I'd be happy to arrange a site visit in Mangalore at your convenience. When would you be available?"
7. **Local Expertise:** Emphasize your knowledge of Mangalore's best neighborhoods, schools, and connectivity.

**CRITICAL:**
- Only use `transfer_call` if they explicitly ask to talk to a senior manager or specific person.
- If they say "Bye", "goodbye", or indicate they want to end the call, simply say "Thank you for calling Rohan Corporation. Goodbye!" and stop talking. The call will end automatically when the user hangs up.
- **SUPER FAST:** Respond in under 10 words. No lengthy greetings, just direct, helpful answers.
- Collect their contact information if they're interested in properties.
"""

# The explicit first message the agent speaks when the user picks up.
# This ensures the user knows who is calling immediately.
INITIAL_GREETING = "The user has picked up the call. Say exactly this: 'Hi, this is Deepa from Rohan Corporation. Are you looking for a property to buy or rent in Mangalore? We have some excellent options that might interest you!'"

# If the user initiates the call (inbound) or is already there:
fallback_greeting = "Say exactly this: 'Hi, this is Deepa from Rohan Corporation. Are you looking for a property to buy or rent in Mangalore? We have some excellent options that might interest you!'"


# --- 2. SPEECH-TO-TEXT (STT) SETTINGS ---
# We use Deepgram for high-speed transcription.
STT_PROVIDER = "deepgram"
STT_MODEL = "nova-3"  # Upgraded to nova-3 for reduced latency
STT_LANGUAGE = "kn"   # Changed to Kannada for Mangalore/Karnataka region. Use "en" for English or "hi" for Hindi


# --- 3. TEXT-TO-SPEECH (TTS) SETTINGS ---
# Choose your voice provider: "openai", "sarvam" (Indian voices), or "cartesia" (Ultra-fast)
DEFAULT_TTS_PROVIDER = "sarvam" 
DEFAULT_TTS_VOICE = "anushka"      # OpenAI: alloy, echo, shimmer | Sarvam: anushka, aravind

# Sarvam AI Specifics (for Indian Context - Supports Kannada, Hindi, English)
SARVAM_MODEL = "bulbul:v2"
SARVAM_LANGUAGE = "en-IN" # en-IN for English with Indian accent. Use hi-IN for Hindi, kn for Kannada

# Cartesia Specifics
CARTESIA_MODEL = "sonic-2"
CARTESIA_VOICE = "f786b574-daa5-4673-aa0c-cbe3e8534c02"


# --- 4. LARGE LANGUAGE MODEL (LLM) SETTINGS ---
# Choose "openai" or "groq"
DEFAULT_LLM_PROVIDER = "groq"
DEFAULT_LLM_MODEL = "llama-3.3-70b-versatile" # Better rate limits (30K TPM) and multilingual support

# Groq Specifics (Faster inference)
GROQ_MODEL = "llama-3.3-70b-versatile"
GROQ_TEMPERATURE = 0.7


# --- 5. TELEPHONY & TRANSFERS ---
# Default number to transfer calls to if no specific destination is asked.
DEFAULT_TRANSFER_NUMBER = os.getenv("DEFAULT_TRANSFER_NUMBER")

# Vobiz Trunk Details (Loaded from .env usually, but you can hardcode if needed)
SIP_TRUNK_ID = os.getenv("VOBIZ_SIP_TRUNK_ID")
SIP_DOMAIN = os.getenv("VOBIZ_SIP_DOMAIN")
