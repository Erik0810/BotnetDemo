# Botnet Simulation and DDoS Attack Demonstration

This project simulates a botnet performing a Distributed Denial of Service (DDoS) attack in a controlled environment, targeting OWASP Juice Shop as the victim application. Using Locust, we simulate multiple compromised machines (bots) in the botnet, each contributing to the DDoS attack. The demonstration includes both an unprotected setup and a protected version using a simplified Web Application Firewall (WAF), showing how automated attacks can be mitigated in real-world scenarios.

## Demo Videos
The first video shows how the simulated botnet overwhelms the target application when no WAF protection is in place:

[▶️ Watch Demo Video of vulnerable application](https://youtu.be/Pp-1xalnz6Y)

The video below shows the result of our attack with the WAF activated:

[▶️ Watch Demo Video with WAF activated](https://youtu.be/K2kQapMitAQY) 

## Prerequisites

### Docker Images
Pull the required Docker images:

```bash
# Pull OWASP Juice Shop image
docker pull bkimminich/juice-shop

# Pull OpenResty (nginx with Lua) image
docker pull openresty/openresty:alpine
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
[2025-10-19 12:16:55,400] DESKTOP-5TEHFMG/INFO/locust.main: Starting web interface at http://localhost:8089
```

Use the Locust web UI to control your botnet:
- Number of users = Number of bots in the botnet
- Spawn rate = How quickly new bots join the attack
- Host = Target of the botnet attack

The Docker container dashboard can be used to monitor the impact of the botnet attack on system resources.

## Part 2: Web Application Firewall Protection Setup

### Starting the Protected Setup
The protected setup uses docker-compose to run both Juice Shop and a simplified WAF. This WAF focuses specifically on bot detection and mitigation, demonstrating core concepts of application-layer filtering and protection. This approach utilizes docker networks to bind juice-shop behind the WAF and open the WAF to Locust on a separate net to have the bot traffic look like its coming from a different outside entity.

1. Create the Docker network so the WAF can redirect to the web app:
```bash
docker network create juice-net
docker network create attack-net --subnet=192.168.99.0/24
```

2. Start the protected setup:
```bash
docker-compose up -d
```

This will start:
- Juice Shop container (protected behind WAF)
- WAF container (exposed on port 8080) with bot detection rules

### Testing the Protection

1. Access the protected application in your browser:
```
http://localhost:8080
```
This should work normally as browser traffic is allowed.

2. Run the botnet simulation:
Access locust on port 8090:8089
Direct traffic to http://waf:80

The WAF will:
1. Detect requests with python-requests in the User-Agent
2. Add the attacking IP to a blocklist
3. Block all future requests from that IP
4. Keep the application accessible to normal browser traffic

You can monitor the WAF logs to see blocked requests:
```bash
docker logs waf
```

While this is a simplified WAF focused on bot protection, it demonstrates fundamental WAF concepts like application-layer filtering, IP blocking, and maintaining legitimate user access during attacks. For production environments, you would typically use a full-featured WAF with additional protections against SQL injection, XSS, and other OWASP Top 10 vulnerabilities.