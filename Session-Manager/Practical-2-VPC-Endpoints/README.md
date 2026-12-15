# Practical 2 – Session Manager using VPC Interface Endpoints

## Objective
Connect to a private EC2 instance using AWS Systems Manager Session Manager without SSH, a PEM key, NAT Gateway, or Internet Gateway.

## AWS Services Used
- Amazon EC2
- Amazon VPC
- VPC Interface Endpoints
- IAM Role
- AWS Systems Manager

## Architecture
A private EC2 instance communicates with Systems Manager through VPC Interface Endpoints using AWS PrivateLink.

## Result
Successfully connected to the private EC2 instance using Session Manager.
