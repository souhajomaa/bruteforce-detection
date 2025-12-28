# Incident Report – SSH Brute Force

## Date
28/12/2024

## Description
Multiple failed SSH login attempts were detected on the Ubuntu server.

## Source IP
192.168.28.10

## Target System
Ubuntu Server (192.168.28.7)

## Evidence
- Log file: /var/log/auth.log
- Multiple "Failed password" entries detected

## Impact
Unauthorized access attempts detected. No successful login.

## Response
- Monitored logs
- Identified source IP
- Prepared mitigation actions

## Severity
Medium

