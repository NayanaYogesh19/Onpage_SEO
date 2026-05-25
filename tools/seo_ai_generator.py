import requests
import os

OPENROUTER_API_KEY = os.getenv(
    "OPENROUTER_API_KEY"
)
print("OPENROUTER KEY:")
print(OPENROUTER_API_KEY)

async def generate_seo_content(

    product_name,

    keyword
):

    prompt = f"""

Generate SEO content in STRICT JSON format.

Product:
{product_name}

Primary Keyword:
{keyword}

Return ONLY valid JSON.

Format:

{{
  "title": "",
  "meta_description": "",
  "h2": [],
  "h3_h6": [],
  "featured_snippet": "",
  "faqs": []
}}

Requirements:

- Make every field unique
- Avoid generic wording
- Use authentic Andhra food tone
- Human sounding
- SEO optimized
- Different for every product
- Different on every run
"""

    response = requests.post(

        "https://openrouter.ai/api/v1/chat/completions",

        headers={

            "Authorization": f"Bearer {OPENROUTER_API_KEY}",

            "Content-Type": "application/json"
        },

        json={

            "model": "openai/gpt-4o-mini",

            "messages": [

                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }
    )

    data = response.json()

    print("OPENROUTER RESPONSE:")
    print(data)

    # -----------------------------------
    # SAFE FALLBACK
    # -----------------------------------

    if "choices" not in data:

        print("OPENROUTER FAILED")

        return {

            "title": f"{product_name} | Jandhyala Foods",

            "meta_description": (

                f"Experience authentic "
                f"{product_name} from "
                f"Jandhyala Foods."
            ),

            "h2": [],

            "h3_h6": [],

            "featured_snippet": (

                f"{product_name} is a "
                f"traditional Andhra specialty."
            ),

            "faqs": [

                f"What is {product_name}?",

                f"How to store {product_name}?",

                f"Where to buy {product_name}?"
            ]
        }

    # -----------------------------------
    # SUCCESS RESPONSE
    # -----------------------------------

    content = data["choices"][0]["message"]["content"]

    return content