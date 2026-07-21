import heapq


class Job:
    def __init__(self, name, length, priority):
        self.name = name
        self.length = length
        self.priority = priority

    def __lt__(self, other):
        return self.priority < other.priority


class CPUScheduler:

    def __init__(self):
        self.waiting_jobs = []
        self.current_job = None

    def add_job(self, name, length, priority):
        heapq.heappush(self.waiting_jobs, Job(name, length, priority))

    def execute_slice(self, time_slice):

        if self.current_job is None and self.waiting_jobs:
            self.current_job = heapq.heappop(self.waiting_jobs)

        if self.current_job is None:
            print(f"Time Slice {time_slice} : CPU Idle")
            return
        self.current_job.length -= 1

        if self.current_job.length == 0:
            print(f"Time Slice {time_slice} : Running {self.current_job.name} (Completed)")
            self.current_job = None
        else:
            print(f"Time Slice {time_slice} : Running {self.current_job.name}")



scheduler = CPUScheduler()

time_slices = int(input("Enter number of time slices: "))

for t in range(1, time_slices + 1):

    print(f"\nTime Slice {t}")

    command = input("Enter command (add/none): ").lower()

    if command == "add":

        name = input("Job Name: ")
        length = int(input("Length: "))
        priority = int(input("Priority: "))

        scheduler.add_job(name, length, priority)

    scheduler.execute_slice(t)