
# AWS Private VPC Practical

## 1. Objective
To create an Amazon VPC with public and private subnets, configure an Internet Gateway and route tables, and launch EC2 instances in the respective subnets.

## 2. AWS Services Used
- Amazon VPC
- Amazon EC2
- Internet Gateway (IGW)
- Subnets
- Route Tables
- Security Groups
- Apache HTTP Server

## 3. VPC Configuration

| Component | Configuration |
|---|---|
| VPC CIDR | 10.0.0.0/16 |
| Public Subnet | 10.0.1.0/24 |
| Private Subnet | 10.0.2.0/24 |
| Internet Gateway | Created and attached |
| Public Route Table | Internet Gateway route |
| Private Route Table | Local VPC route |
| EC2 Instances | Public and Private |

## 4. Practical Steps

### Step 1: Create VPC
- Open AWS VPC Dashboard.
- Select Create VPC.
- Enter the VPC name.
- Configure IPv4 CIDR as 10.0.0.0/16.
- Create the VPC.

### Step 2: Create Subnets
- Create a public subnet.
- Select the created VPC.
- Configure CIDR as 10.0.1.0/24.
- Create another subnet named private.
- Configure CIDR as 10.0.2.0/24.

### Step 3: Create Internet Gateway
- Navigate to Internet Gateways.
- Click Create Internet Gateway.
- Enter a name.
- Attach it to the created VPC.

### Step 4: Configure Public Route Table
- Create a route table named public-rt.
- Select the created VPC.
- Add route 0.0.0.0/0.
- Set the Internet Gateway as the target.
- Associate the public subnet.

### Step 5: Configure Private Route Table
- Create another route table named private-rt.
- Select the same VPC.
- Associate the private subnet.
- Keep the local VPC route.

### Step 6: Launch EC2 Instances
- Navigate to EC2 Dashboard.
- Launch an instance in the public subnet.
- Launch another instance in the private subnet.
- Select the required VPC and subnet.
- Configure key pair and security group.

### Step 7: Install Apache Web Server
- Connect to the public EC2 instance.
- Install Apache HTTP Server using the package manager.
- Start and enable the Apache service.
- Create a test HTML page inside /var/www/html.

### Step 8: Verify the Web Server
- Copy the public IPv4 address of the public EC2 instance.
- Open the IP address in a browser.
- Verify the message: "welcome to public".

## 5. Result

Successfully created a VPC with public and private subnet architecture, configured Internet Gateway and route tables, launched EC2 instances, and hosted a test webpage using Apache HTTP Server.

## 6. Learning Outcomes
- Understanding VPC architecture.
- Creating public and private subnets.
- Configuring Internet Gateway.
- Understanding route tables and subnet associations.
- Launching EC2 instances inside a custom VPC.
- Hosting a basic webpage using Apache.
