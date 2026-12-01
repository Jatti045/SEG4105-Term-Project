"""Load profile: managers browsing the dashboard while the fridges poll for config."""

from locust import HttpUser, between, task


class Manager(HttpUser):
    wait_time = between(0.5, 2)

    @task(4)
    def stock(self):
        self.client.get("/api/manager/stock")

    @task(3)
    def floor(self):
        self.client.get("/api/manager/floor")

    @task(3)
    def alerts(self):
        self.client.get("/api/manager/alerts")

    @task(2)
    def history_week(self):
        self.client.get("/api/manager/history?period=week", name="/api/manager/history?period=week")

    @task(1)
    def history_year(self):
        self.client.get("/api/manager/history?period=year", name="/api/manager/history?period=year")

    @task(2)
    def products(self):
        self.client.get("/api/products")

    @task(1)
    def fridge_config(self):
        self.client.get("/api/fridges/1/configuration", name="/api/fridges/{id}/configuration")
