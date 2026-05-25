import os
import requests

from requests.auth import HTTPBasicAuth

from dotenv import load_dotenv

load_dotenv()


LOGIN = os.getenv(
    "DATAFORSEO_LOGIN"
)

PASSWORD = os.getenv(
    "DATAFORSEO_PASSWORD"
)


async def get_keyword_data(keyword):

    try:

        print(f"Fetching REAL SEO metrics for: {keyword}")

        url = "https://api.dataforseo.com/v3/dataforseo_labs/google/keyword_overview/live"

        payload = [
            {
                "keywords": [keyword],
                "location_name": "India",
                "language_name": "English"
            }
        ]

        response = requests.post(

            url,

            auth=HTTPBasicAuth(
                LOGIN,
                PASSWORD
            ),

            json=payload,

            timeout=30
        )

        data = response.json()

        print("DATAFORSEO RESPONSE:")
        print(data)

        task = data["tasks"][0]

        result = task["result"][0]

        # NO RESULTS

        if not result["items"]:

            return {

                "keyword": keyword,

                "volume": 0,

                "competition": 0,

                "cpc": 0,

                "keyword_difficulty": 0,

                "intent": ""
            }

        item = result["items"][0]

        keyword_info = item.get(
            "keyword_info",
            {}
        )

        keyword_properties = item.get(
            "keyword_properties",
            {}
        )

        search_intent = item.get(
            "search_intent_info",
            {}
        )

        return {

            "keyword": keyword,

            "volume": keyword_info.get(
                "search_volume",
                0
            ),

            "competition": keyword_info.get(
                "competition",
                0
            ),

            "cpc": keyword_info.get(
                "cpc",
                0
            ),

            "keyword_difficulty": keyword_properties.get(
                "keyword_difficulty",
                0
            ),

            "intent": search_intent.get(
                "main_intent",
                ""
            )
        }

    except Exception as e:

        print(f"DATAFORSEO ERROR: {e}")

        return {

            "keyword": keyword,

            "volume": 0,

            "competition": 0,

            "cpc": 0,

            "keyword_difficulty": 0,

            "intent": ""
        }
async def get_keyword_rank(
    keyword,
    domain
):

    try:

        print(f"FETCHING RANKING FOR: {keyword}")

        url = "https://api.dataforseo.com/v3/serp/google/organic/live/advanced"

        payload = [
            {
                "keyword": keyword,
                "location_name": "India",
                "language_name": "English",
                "device": "desktop"
            }
        ]

        response = requests.post(

            url,

            auth=HTTPBasicAuth(
                LOGIN,
                PASSWORD
            ),

            json=payload,

            timeout=30
        )

        data = response.json()

        print("RANKING RESPONSE:")
        print(data)

        tasks = data.get(
            "tasks",
            []
        )

        if not tasks:

            return ""

        result = tasks[0].get(
            "result",
            []
        )

        if not result:

            return ""

        items = result[0].get(
            "items",
            []
        )

        if not items:

            return ""

        for item in items:

            item_domain = item.get(
                "domain",
                ""
            )

            if domain.replace(
                "https://",
                ""
            ).replace(
                "http://",
                ""
            ) in item_domain:

                return item.get(
                    "rank_absolute",
                    ""
                )

        return ""

    except Exception as e:

        print(f"RANK FETCH ERROR: {e}")

        return ""