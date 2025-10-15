# task_manager.py
import random

TASKS = {
    "play_minigame": {
        "description": "Juega un minijuego",
        "reward": 20,
        "condition": lambda roxy, **kwargs: kwargs.get("minigame_played", False)
    },
    "max_morale": {
        "description": "Alcanza el 100% de moral",
        "reward": 15,
        "condition": lambda roxy, **kwargs: roxy.morale >= 100
    },
    "recharge": {
        "description": "Recarga a Roxy",
        "reward": 10,
        "condition": lambda roxy, **kwargs: kwargs.get("recharged", False)
    }
}

class TaskManager:
    def __init__(self, roxy):
        self.roxy = roxy
        self.daily_tasks = []

    def generate_daily_tasks(self):
        self.daily_tasks = random.sample(list(TASKS.keys()), 2)

    def check_task_completion(self, event_type, **kwargs):
        for task_id in self.daily_tasks:
            task = TASKS[task_id]
            if task["condition"](self.roxy, **kwargs):
                self.complete_task(task_id)

    def complete_task(self, task_id):
        if task_id in self.daily_tasks:
            reward = TASKS[task_id]["reward"]
            self.roxy.coins += reward
            self.daily_tasks.remove(task_id)
            print(f"Tarea completada: {TASKS[task_id]['description']}. Recompensa: {reward} monedas.")

    def get_task_descriptions(self):
        return [TASKS[task_id]["description"] for task_id in self.daily_tasks]