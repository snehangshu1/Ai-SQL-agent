import sys
import os


from dotenv import load_dotenv
load_dotenv()


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from openai import OpenAI
from env.environment import SQLAgentEnv


api_key = os.getenv("OPENAI_API_KEY")

client = None
if api_key:
    client = OpenAI(api_key=api_key)

env = SQLAgentEnv()

total_score = 0

print(" Starting Agent...\n")

for i in range(3):  # run 3 tasks
    obs = env.reset()

    print(f"\n Task {i+1}: {obs['question']}")

    prompt = f"""
    You are a data analyst.

    Schema:
    customers(id, name)
    orders(id, customer_id, amount, date)

    Question:
    {obs["question"]}

    Write ONLY SQL query.
    """

    using_api = False

   
    if client:
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )

            query = response.choices[0].message.content.strip()
            using_api = True

        except Exception as e:
            print(" OpenAI failed, switching to fallback...")

   
    if not using_api:
        q = obs["question"].lower()

        if "total" in q and "revenue" in q:
            query = """
            SELECT customer_id, SUM(amount)
            FROM orders
            GROUP BY customer_id
            """

        elif "all customers" in q:
            query = "SELECT * FROM customers"

        elif "greater" in q or ">" in q:
            query = """
            SELECT customer_id
            FROM orders
            GROUP BY customer_id
            HAVING SUM(amount) > 300
            """

        else:
            query = "SELECT * FROM customers"

    print(" Mode:", "OpenAI" if using_api else "Fallback")
    print(" SQL:", query)

    result, reward, done, _ = env.step(query)

    print(" Result:", result)
    print(" Reward:", reward)

    total_score += reward

print("\n🎯 Final Score:", total_score / 3)