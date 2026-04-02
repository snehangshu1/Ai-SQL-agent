import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from env.environment import SQLAgentEnv

def agent(obs):
    question = obs["question"].lower()

    if "total revenue" in question:
        return """
        SELECT customer_id, SUM(amount)
        FROM orders
        GROUP BY customer_id
        """

    elif "all customers" in question:
        return "SELECT * FROM customers"

    elif "revenue > 300" in question:
        return """
        SELECT customer_id
        FROM orders
        GROUP BY customer_id
        HAVING SUM(amount) > 300
        """

    return "SELECT * FROM customers"
env = SQLAgentEnv()
obs = env.reset()

query = agent(obs)
prompt = f"""
You are a data analyst.

Schema:
customers(id, name)
orders(id, customer_id, amount, date)

Question:
{obs["question"]}

Write ONLY SQL query.
"""




print("SQL:", query)

result, reward, done, _ = env.step(query)

print("Result:", result)
print("Reward:", reward)