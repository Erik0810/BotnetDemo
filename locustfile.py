from locust import HttpUser, task, between

class JuiceShopUser(HttpUser):
    wait_time = between(1, 3)

    @task(2)
    def view_home(self):
        self.client.get("/")

    @task(1)
    def view_products(self):
        self.client.get("/#/about")

    @task(1)
    def view_login_page(self):
        self.client.get("/#/login")