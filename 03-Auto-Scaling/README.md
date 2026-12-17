# AWS Auto Scaling Practical

## Objective
To configure AWS Auto Scaling with an Application Load Balancer and monitor the web servers using CloudWatch.

## AWS Services Used
- Amazon EC2
- Launch Templates
- Application Load Balancer (ALB)
- Target Groups
- Auto Scaling Groups
- Amazon CloudWatch

## Practical Steps

### 1. Create Launch Templates
- Create launch templates for EC2 instances.
- Configure the required instance settings.
- Use the launch templates when creating the Auto Scaling Group.

### 2. Configure Target Group
- Create a target group for EC2 instances.
- Configure the target group to use HTTP on port 80.
- Configure health checks.

### 3. Configure Application Load Balancer
- Create an Application Load Balancer.
- Configure network mapping across Availability Zones.
- Associate the target group with the load balancer.

### 4. Create Auto Scaling Group
- Create an Auto Scaling Group using a launch template.
- Select the VPC and subnets.
- Attach the target group.
- Review the health check and capacity settings.

### 5. Configure CloudWatch Alarms
- Create CloudWatch alarms to monitor the Auto Scaling environment.
- Review the alarm states and monitoring information.

### 6. Configure the Web Server
Install and start Apache on the EC2 instances:

```bash
sudo yum install httpd -y
sudo systemctl start httpd
sudo systemctl enable httpd
```

### 7. Verify the Web Application
- Open the Application Load Balancer DNS name in a browser.
- Verify that the web page is accessible.
- Check the Auto Scaling Group and target group health.
- Review CloudWatch alarm states.

## Result
Successfully configured an AWS Auto Scaling environment integrated with an Application Load Balancer and CloudWatch monitoring.

## Learning Outcomes
- Understanding Launch Templates.
- Configuring Auto Scaling Groups.
- Integrating Auto Scaling with an ALB.
- Monitoring resources using CloudWatch.
- Understanding EC2 health checks and scaling.
