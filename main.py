from concurrent.futures import ThreadPoolExecutor
import time

class TaskManager:
    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.executor = ThreadPoolExecutor(max_workers=max_workers)

    def submit_task(self, task):
        return self.executor.submit(task)

    def shutdown(self):
        self.executor.shutdown()

def task1():
    time.sleep(2)
    print("Task 1 completed")

def task2():
    time.sleep(3)
    print("Task 2 completed")

def task3():
    time.sleep(1)
    print("Task 3 completed")

manager = TaskManager(3)
future1 = manager.submit_task(task1)
future2 = manager.submit_task(task2)
future3 = manager.submit_task(task3)

print("All tasks submitted")
time.sleep(4)
manager.shutdown()