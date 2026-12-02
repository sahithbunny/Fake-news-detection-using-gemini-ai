import json
from google import genai
from django.conf import settings
class GeminiAnalysisError(Exception): pass
def analyze_with_gemini(headline, article_text, source_url=""):
    if not settings.GEMINI_API_KEY:
        raise GeminiAnalysisError("Gemini API key missing. Add GEMINI_API_KEY to your .env file.")
    prompt=f'''
Assess this news text cautiously. You do not have guaranteed live web access.
Do not invent citations, URLs, sources, dates or verification results. A writing style
alone is not proof of misinformation. If evidence is insufficient, choose inconclusive.
Return only JSON with keys: verdict (exactly likely_credible, likely_misleading,
or inconclusive), confidence (integer 0-100, preliminary estimate not probability),
summary, reasoning, claims_to_check (array max 5), verification_steps (array max 5),
limitations. Distinguish textual signals from independently verified facts.
Headline: {headline}
User-provided URL (not verified): {source_url or "None"}
Article: {article_text[:18000]}
'''
    try:
        client=genai.Client(api_key=settings.GEMINI_API_KEY)
        response=client.models.generate_content(model=settings.GEMINI_MODEL,contents=prompt,config={"response_mime_type":"application/json","temperature":0.2})
        raw=(response.text or "").strip()
        if raw.startswith("```"): raw=raw.split("\n",1)[-1].rsplit("```",1)[0].strip()
        obj=json.loads(raw)
        verdict=obj.get("verdict","inconclusive")
        if verdict not in ("likely_credible","likely_misleading","inconclusive"): verdict="inconclusive"
        def arr(v): return [str(x)[:700] for x in v[:5] if str(x).strip()] if isinstance(v,list) else []
        return dict(verdict=verdict,confidence=max(0,min(100,int(obj.get("confidence",0)))),summary=str(obj.get("summary",""))[:3000],reasoning=str(obj.get("reasoning",""))[:6000],claims_to_check=arr(obj.get("claims_to_check")),verification_steps=arr(obj.get("verification_steps")),limitations=str(obj.get("limitations",""))[:2000])
    except GeminiAnalysisError: raise
    except Exception as e: raise GeminiAnalysisError("Gemini request failed. Check your API key, model availability, internet connection and API quota.") from e
