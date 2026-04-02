import gradio as gr
from env.environment import SQLAgentEnv
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

env = SQLAgentEnv()


history = []
scores = []


def agent(obs):
    question = obs["question"]

    schema = """
    Tables:
    customers(id, name)
    orders(id, customer_id, amount, date)
    """
    prompt = f"""
You are an expert SQL assistant.

Understand typos and user intent.

Convert the question into SQL.

Schema:
{schema}

Question: {question}

Return ONLY SQL query.
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        sql_query = response.choices[0].message.content.strip()
        return sql_query

    except Exception:
        return "SELECT * FROM customers"
    
def explain_sql(query):
    try:
        prompt = f"Explain this SQL query simply: {query}"

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        if response and response.choices:
            return response.choices[0].message.content.strip()
        else:
            return "No explanation generated"

    except Exception as e:
        return f"Error: {str(e)}"

def fix_sql(query, error):
    prompt = f"""
    Fix this SQL query.

    Query:
    {query}

    Error:
    {error}

    Return only corrected SQL.
    """

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content.strip()

    except:
        return query        



def run(user_input):
    obs = env.reset()
    obs["question"] = user_input

    thinking = "🤖 AI analyzing your question..."

    
    query = agent(obs)

   
    if "select" not in query.lower():
        query = "SELECT * FROM customers"

    
    try:
        result, reward, _, _ = env.step(query)
    except Exception as e:
        result = f"Error: {str(e)}"
        reward = 0

# Step 3
    if isinstance(result, str):
       fixed_query = fix_sql(query, result)

       try:
        result, reward, _, _ = env.step(fixed_query)
       except Exception as e:
         result = f"Error: {str(e)}"
         reward = 0
   
       query = fixed_query

    
    explanation = explain_sql(query)

   
    scores.append(reward)
    avg_score = round(sum(scores) / len(scores), 2)

    history.append(f"{user_input} → {reward}")

    level = " Advanced" if avg_score > 0.8 else " Intermediate"
  
    thinking = str(thinking)
    query = str(query)
    result = str(result)
    explanation = str(explanation)
    level = str(level)

    history_safe = "\n".join([str(h) for h in history])

   
    reward = float(reward) if isinstance(reward, (int, float)) else 0.0
    avg_score = float(avg_score) if isinstance(avg_score, (int, float)) else 0.0

    return (
        str(thinking),
        str(query),
        str(result),
        float(reward) if isinstance(reward, (int, float)) else 0.0,
        float(avg_score) if isinstance(avg_score, (int, float)) else 0.0,
        str(history_safe),
        str(level),
        str(explanation)
    )
custom_css = """
body {
    background-color: #0d0d0d;
}

.gradio-container {
    background: linear-gradient(135deg, #0d0d0d, #1a1a1a);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

textarea, input {
    background-color: #1f1f1f !important;
    color: white !important;
    border-radius: 10px !important;
    border: 1px solid #ff6600 !important;
}

button {
    background: linear-gradient(135deg, #ff6600, #ff3300) !important;
    color: white !important;
    border-radius: 10px !important;
    font-weight: bold !important;
}

h1 {
    color: #ff6600;
    text-align: center;
}

label {
    color: #ff6600 !important;
    font-weight: bold;
}
"""


with gr.Blocks(css=custom_css) as demo:

    gr.Markdown(" AI SQL Agent ")
    gr.Markdown("Agent → Think → Generate SQL → Execute → Score")

    user_input = gr.Textbox(label="Ask SQL Question")

    submit_btn = gr.Button("Generate")

    with gr.Row():
        thinking = gr.Textbox(label="Thinking")
        sql_query = gr.Textbox(label="SQL Query")

    with gr.Row():
        result = gr.Textbox(label="Result")
        reward = gr.Number(label="Reward")

    avg_score = gr.Number(label="Avg Score")
    history_box = gr.Textbox(label="History")
    level = gr.Textbox(label="Level")
    explanation = gr.Textbox(label="SQL Explanation")

    submit_btn.click(
        fn=run,
        inputs=user_input,
        outputs=[
    thinking,
    sql_query,
    result,
    reward,
    avg_score,
    history_box,
    level,
    explanation
]
    )


demo.launch(share=True)