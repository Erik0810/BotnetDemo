# Botnet Simulation and DDoS Attack Demonstration

This project simulates a botnet performing a Distributed Denial of Service (DDoS) attack in a controlled environment, targeting OWASP Juice Shop as the victim application. Using Locust, we simulate multiple compromised machines (bots) in the botnet, each contributing to the DDoS attack. The demonstration includes both an unprotected setup and a protected version using a Web Application Firewall (WAF), showing how botnets can be mitigated in real-world scenarios. This educational setup helps understand botnet mechanics, DDoS attack patterns, and defense strategies.

## Demo Video
Below is a demonstration of the botnet attack against our unprotected target:

https://github.com/Erik0810/BotnetDemo/raw/main/demo-videos/no-waf-demo.mp4

The video shows how the simulated botnet overwhelms the target application when no WAF protection is in place.

## Prerequisites

### Docker Images
Pull the required Docker images:

```bash
# Pull OWASP Juice Shop image
docker pull bkimminich/juice-shop

# Pull OWASP ModSecurity image
docker pull owasp/modsecurity-crs:4.19.0-nginx-alpine-202510180710 (or latest version)
```

### Load Testing Tool
Install Locust using pip:

```bash
pip install locust
```

## Part 1: Vulnerable Setup

### Running Juice Shop Container
Run the Juice Shop Docker container locally on port 3000 with CPU and memory limits:

```bash
docker run -d \
  --name juice-shop \
  --cpus="2" \
  --memory="2g" \
  -p 127.0.0.1:3000:3000 \
  bkimminich/juice-shop
```

### Launching the Botnet Simulation
Start Locust from the directory containing `locustfile.py`. Each Locust user simulates a compromised machine in our botnet:

```bash
locust -f locustfile.py --host http://127.0.0.1:3000
```

Expected output:
```
[2025-10-19 12:16:55,400] DESKTOP-5TEHFMG/INFO/locust.main: Starting Locust 2.41.6
[2025-10-19 12:16:55,400] DESKTOP-5TEHFMG/INFO/locust.main: Starting web interface at http://localhost:8089, press enter to open your default browser.
```

Use the Locust web UI to control your botnet:
- Number of users = Number of bots in the botnet
- Spawn rate = How quickly new bots join the attack
- Host = Target of the botnet attack

The Docker container dashboard can be used to monitor the impact of the botnet attack on system resources.

## Part 2: WAF Protection Setup (Work in Progress)

### Protected Version Setup
Run the WAF-protected version on port 3001:

```bash
docker run -d \
  --name juice-shop-waf \
  --cpus="2" \
  --memory="2g" \
  -p 3001:3000 \
  bkimminich/juice-shop
```

### Network Configuration
Create and connect juice-shop-waf to a dedicated Docker network:

```bash
docker network create juice-net
docker network connect juice-net juice-shop-waf
```

### WAF Configuration
Start the WAF connected to juice-net:

```bash
docker run -d \
  --name waf \
  --network juice-net \
  -p 8080:80 \
  -v /c/Users/erikk/desktop/in4210_botnet/nginx-conf/juice-shop.conf:/etc/nginx/conf.d/juice-shop.conf:ro \
  owasp/modsecurity-crs:4.19.0-nginx-alpine-202510180710
```

### Testing the Setup
Test the connection between WAF and juice-shop-waf:

```bash
winpty docker exec -it waf curl http://juice-shop-waf:3000
```

To demonstrate the WAF's effectiveness against the botnet attack, direct the simulated botnet traffic to port 8080 instead of port 3000. This will show how the WAF can protect against distributed attacks by filtering and rate limiting the malicious traffic from the botnet.
