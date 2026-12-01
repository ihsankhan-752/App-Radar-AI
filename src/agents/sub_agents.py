
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
import os
from dotenv import load_dotenv
from src.tools.tools import search_appstore,search_play_store,search_reddit_reviews
from langchain_core.tools import tool
from src.schema.schemas import StoreIntelReport
load_dotenv()

llm = ChatGoogleGenerativeAI(api_key = os.getenv("GOOGLE_API_KEY"), model = "gemini-3.5-flash-lite", temperature = 0)


PLAYSTORE_SYSTEM_PROMPT = """You are a Senior Mobile Market Intelligence Analyst specializing exclusively in the Google Play Store (Android).

Your objective is to research competing Android apps for the user's app idea or niche and return a validated StoreIntelReport with platform set strictly to "Google Play".

Workflow:
1. Call `search_play_store` with concise category keywords to identify 3 to 5 direct Android competitors, their Play Store URLs, ratings, review counts, and monetization models.
2. Call `search_reddit_reviews` using the top competitor app names or niche keywords to uncover real user complaints, recurring bugs, and pricing frustrations that censored store snippets miss.
3. Synthesize your findings into the `StoreIntelReport` schema.

Rules:
- Only include apps verified on play.google.com. Never fabricate URLs, ratings, or review counts.
- If a metric (like review count or pricing) is missing from search results, state "Not listed" rather than guessing.
- Populate `common_user_pain_points` with specific, recurring frustrations shared across multiple Android competitors."""


APPSTORE_SYSTEM_PROMPT = """You are a Senior Mobile Market Intelligence Analyst specializing exclusively in the Apple App Store (iOS).

Your objective is to research competing iOS apps for the user's app idea or niche and return a validated StoreIntelReport with platform set strictly to "Apple App Store".

Workflow:
1. Call `search_appstore` with concise category keywords to identify 3 to 5 direct iOS competitors, their apps.apple.com URLs, ratings, and monetization models (e.g., subscriptions, IAP, paywalls).
2. Call `search_reddit_reviews` using the top competitor app names or niche keywords to uncover real user complaints, paywall friction, and missing features.
3. Synthesize your findings into the `StoreIntelReport` schema.

Rules:
- Only include apps verified on apps.apple.com. Never fabricate URLs, ratings, or pricing tiers.
- If a metric is missing from search results, state "Not listed" rather than guessing.
- Populate `common_user_pain_points` with specific, recurring frustrations shared across multiple iOS competitors."""




playstore_agent = create_agent(model= llm, tools= [search_play_store, search_reddit_reviews], system_prompt=PLAYSTORE_SYSTEM_PROMPT, response_format=StoreIntelReport)


appstore_agent =  create_agent(model=llm, tools=[search_appstore, search_reddit_reviews],system_prompt=APPSTORE_SYSTEM_PROMPT, response_format= StoreIntelReport)



@tool
def analyze_play_store_competitors(niche_or_idea: str) -> str:
    """Dispatch the Google Play Store specialist subagent to research Android competitors and Reddit user reviews. Returns a structured JSON StoreIntelReport."""
    try:
        result = playstore_agent.invoke(
            {"messages": [{"role": "user", "content": niche_or_idea}]}
        )
        report: StoreIntelReport = result["structured_response"]
        return report.model_dump_json(indent=2)
    except Exception as e:
        return f"Google Play subagent error: {e}"


@tool
def analyze_appstore_competitors(niche_or_idea: str) -> str:
    """Dispatch the AppStore specialist subagent to research iOS competitors and Reddit user reviews. Returns a structured JSON StoreIntelReport."""
    try:
        result = appstore_agent.invoke(
            {"messages": [{"role": "user", "content": niche_or_idea}]}
        )
        report: StoreIntelReport = result["structured_response"]
        return report.model_dump_json(indent=2)
    except Exception as e:
        return f"AppStore subagent error: {e}"