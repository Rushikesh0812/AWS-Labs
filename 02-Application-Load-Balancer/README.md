
# AWS Application Load Balancer (ALB) Practical

## 1. Objective
To configure an Application Load Balancer (ALB) in AWS and distribute incoming HTTP traffic across multiple EC2 web servers using a target group.

## 2. AWS Services Used
- Amazon EC2
- Application Load Balancer (ALB)
- Target Groups
- VPC
- Subnets
- Security Groups
- Apache HTTP Server

## 3. Architecture

Client Browser
      |
      v
Application Load Balancer
      |
      v
Target Group (HTTP:80)
      |
      +----------------+
      |                |
      v                v
   Server 1         Server 2
   HTTP:80          HTTP:80

## 4. Practical Steps

### Step 1: Check EC2 Instances
- Open the EC2 Dashboard.
- Check the available EC2 instances.
- Identify the two web servers used for the practical.

### Step 2: Create Application Load Balancer
- Navigate to EC2 → Load Balancers.
- Click Create Load Balancer.
- Select Application Load Balancer.
- Enter the load balancer name.
- Select Internet-facing scheme.
- Select the required IP address type.

### Step 3: Configure Network Mapping
- Select the VPC containing the web servers.
- Select subnets in multiple Availability Zones.
- Configure the required security group.
- Allow inbound HTTP traffic on port 80.

### Step 4: Create Target Group
- Navigate to Target Groups.
- Click Create Target Group.
- Select Instances as the target type.
- Select HTTP protocol.
- Set port to 80.
- Select the same VPC.
- Configure health check settings.

### Step 5: Register EC2 Instances
- Select the two EC2 web-server instances.
- Add them as registered targets.
- Verify the target port is 80.

### Step 6: Configure ALB Listener
- Configure an HTTP listener on port 80.
- Set the default action to forward traffic to the target group.

### Step 7: Create Load Balancer
- Review all configurations.
- Click Create Load Balancer.
- Wait until its state becomes Active.

### Step 8: Install Apache on Both Servers

Connect to Server 1 and Server 2.

Install Apache HTTP Server:

```bash
sudo yum install httpd -y
```

Start and enable Apache:

```bash
sudo systemctl start httpd
sudo systemctl enable httpd
```

### Step 9: Create Different Web Pages

On Server 1:

```bash
echo "welcome to server 1" | sudo tee /var/www/html/index.html
```

On Server 2:

```bash
echo "welcome to server 2" | sudo tee /var/www/html/index.html
```

### Step 10: Verify Load Balancing
- Copy the DNS name of the Application Load Balancer.
- Open it in a web browser.
- Refresh the browser multiple times.
- Verify that requests reach the different backend servers.

## 5. Request Flow

Client Browser → Application Load Balancer → Target Group → EC2 Web Servers.

The ALB uses health checks to identify healthy targets before forwarding traffic.

## 6. Result

Successfully created an internet-facing Application Load Balancer and configured a target group with two EC2 web servers.

Verified that the ALB distributes HTTP requests and both backend servers respond with their respective web pages.

## 7. Learning Outcomes
- Understanding Application Load Balancer.
- Creating and configuring target groups.
- Registering EC2 instances.
- Configuring HTTP listeners.
- Understanding health checks.
- Distributing traffic across multiple EC2 instances.
