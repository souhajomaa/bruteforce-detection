# Firewall Response – SSH Brute Force

## Date
2024-12-28

## Incident
Multiple failed SSH login attempts detected from IP 192.168.28.10.

## Action Taken
- UFW firewall enabled
- Source IP blocked using:
  sudo ufw deny from 192.168.28.10

## Result
Connection attempts from attacker IP are now blocked.

## Status
Mitigated

