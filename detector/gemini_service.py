
import json
from google import genai
from django.conf import settings


class GeminiAnalysisError(Exception):
    pass


def analyze_with_gemini(headline, article_text, source_url=""):

    # Check API key
    if not settings.GEMINI_API_KEY:
        raise GeminiAnalysisError(
            "Gemini API key is missing. Add GEMINI_API_KEY in Render Environment."
        )

    # Gemini prompt
    prompt = f"""
Assess this news text cautiously. You do not have guaranteed live web access.

Do not invent citations, URLs, sources, dates or verification results.
A writing style alone is not proof of misinformation.
If evidence is insufficient, choose inconclusive.

Return only JSON with these keys:

verdict (exactly likely_credible, likely_misleading, or inconclusive)
confidence (integer 0-100, preliminary estimate, not probability)
summary
reasoning
claims_to_check (array max 5)
verification_steps (array max 5)
limitations

Distinguish textual signals from independently verified facts.

Headline: {headline}

User-provided URL (not verified): {source_url or "None"}

Article:
{article_text[:18000]}
"""

    try:
        # Create Gemini client
        client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        # Send request to Gemini
        response = client.models.generate_content(
            model=settings.GEMINI_MODEL,
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "temperature": 0.2,
            },
        )

        # Get response
        raw = (response.text or "").strip()

        if not raw:
            raise GeminiAnalysisError(
                "Gemini returned an empty response."
            )

        # Remove Markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[-1].rsplit("```", 1)[0].strip()

        # Convert JSON response
        obj = json.loads(raw)

        # Validate verdict
        verdict = obj.get("verdict", "inconclusive")

        if verdict not in (
            "likely_credible",
            "likely_misleading",
            "inconclusive",
        ):
            verdict = "inconclusive"

        # Validate arrays
        def arr(value):
            if not isinstance(value, list):
                return []

            return [
                str(item)[:700]
                for item in value[:5]
                if str(item).strip()
            ]

        # Return analysis
        return {
            "verdict": verdict,

            "confidence": max(
                0,
                min(100, int(obj.get("confidence", 0)))
            ),

            "summary": str(
                obj.get("summary", "")
            )[:3000],

            "reasoning": str(
                obj.get("reasoning", "")
            )[:6000],

            "claims_to_check": arr(
                obj.get("claims_to_check")
            ),

            "verification_steps": arr(
                obj.get("verification_steps")
            ),

            "limitations": str(
                obj.get("limitations", "")
            )[:2000],
        }

    except GeminiAnalysisError:
        raise

    except Exception as e:

        # Print actual error in Render logs
        print(
            f"GEMINI API ERROR: {type(e).__name__}: {str(e)}",
            flush=True,
        )

        raise GeminiAnalysisError(
            "Gemini request failed. Check Render logs for the actual error."
        ) from e
