from locust import HttpUser, task, between
import socket
import requests
from urllib3.poolmanager import PoolManager
import urllib3

class SourceIPAdapter(requests.adapters.HTTPAdapter):
    def __init__(self, source_ip, *args, **kwargs):
        self.source_ip = source_ip
        super().__init__(*args, **kwargs)

    def init_poolmanager(self, connections, maxsize, block=False):
        self.poolmanager = PoolManager(
            num_pools=connections,
            maxsize=maxsize,
            block=block,
            source_address=(self.source_ip, 0)
        )

class JuiceShopUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        # Create a session with custom source IP
        session = requests.Session()
        adapter = SourceIPAdapter(
            source_ip='127.0.0.2',
            pool_connections=100,
            pool_maxsize=100,
            pool_block=True
        )
        session.mount('http://', adapter)
        session.mount('https://', adapter)
        # Replace the client's session
        self.client.session = session

    @task(2)
    def view_home(self):
        self.client.get("/")

    @task(1)
    def view_products(self):
        self.client.get("/#/about")

    @task(1)
    def view_login_page(self):
        self.client.get("/#/login")