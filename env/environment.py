from env.database import init_db
import random

class SQLAgentEnv:
    def __init__(self):
        
        self.conn, self.cursor = init_db()

        
        self.tasks = [
            {
                "question": "Find total revenue per customer",
                "expected": [(1, 400.0), (2, 200.0)]
            },
            {
                "question": "How many customers",
                "expected": [(2,)]
            },
            {
                "question": "Show Bob",
                "expected": [(2, "Bob")]
            }
        ]

        
        self.task = random.choice(self.tasks)

    
    def reset(self):
        self.task = random.choice(self.tasks)

        return {
            "question": self.task["question"],
            "schema": {
                "customers": ["id", "name"],
                "orders": ["id", "customer_id", "amount", "date"]
            }
        }

    
    def step(self, query):
        try:
            
            self.cursor.execute(query)
            result = self.cursor.fetchall()

            expected = self.task.get("expected", [])

            if result == expected:
                reward = 1.0   
            elif len(result) > 0:
                reward = 0.7   
            else:
                reward = -0.5 

            done = True

            return result, reward, done, {}

        except Exception as e:
            
            return str(e), -0.5, True, {}