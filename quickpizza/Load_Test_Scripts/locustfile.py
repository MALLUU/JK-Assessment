from locust import HttpUser, task, between


class QuickPizzaUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        pass

    @task(3)
    def home(self):
        self.client.get("/")

    @task(5)
    def quotes(self):
        self.client.get("/api/quotes")

    @task(5)
    def names(self):
        self.client.get("/api/names")

    @task(5)
    def adjectives(self):
        self.client.get("/api/adjectives")

    @task(2)
    def readiness(self):
        self.client.get("/ready")

    @task(2)
    def liveness(self):
        self.client.get("/healthz")

    @task(1)
    def http_get(self):
        self.client.get("/api/get")

    @task(1)
    def echo_post(self):
        self.client.post("/api/post", data="hello from locust")
