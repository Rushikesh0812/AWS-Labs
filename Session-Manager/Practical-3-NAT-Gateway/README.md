# Practical 3 – Session Manager using NAT Gateway

## Objective
Connect to a private EC2 instance using AWS Systems Manager Session Manager through a NAT Gateway.

## AWS Services Used
- Amazon EC2
- Amazon VPC
- Public and Private Subnets
- Internet Gateway
- NAT Gateway
- IAM Role
- AWS Systems Manager

## Architecture
The private EC2 instance accesses AWS Systems Manager through outbound internet connectivity provided by the NAT Gateway.

## Result
Successfully connected to the private EC2 instance using Session Manager without SSH or a PEM key.
