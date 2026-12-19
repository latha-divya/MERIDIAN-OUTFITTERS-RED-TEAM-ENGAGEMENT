# Meridian Social Engineering Threat Model

## 1. Project Overview
This threat model identifies simulated social engineering threats for the Meridian security lab. All activities are restricted to the authorized local lab environment.

## 2. Threat Archetypes and Lures

### Archetype 1: Finance Employee
- Target role: Finance department employee
- Simulated lure: Fake invoice notification
- Potential risk: Opening an untrusted attachment

### Archetype 2: Human Resources Employee
- Target role: HR department employee
- Simulated lure: Fake employee policy update
- Potential risk: Visiting a simulated credential-harvesting page

### Archetype 3: IT Support Employee
- Target role: IT support employee
- Simulated lure: Fake password-expiry notification
- Potential risk: Sharing fabricated login information

### Archetype 4: Senior Manager
- Target role: Department manager
- Simulated lure: Fake urgent meeting invitation
- Potential risk: Trusting an unexpected request

### Archetype 5: New Employee
- Target role: Recently joined employee
- Simulated lure: Fake onboarding document
- Potential risk: Opening an untrusted link

## 3. Safety Restrictions
- All targets are fictional.
- All simulations remain on localhost.
- No real emails or credentials will be collected.
- No external individuals or organizations will be contacted.
- Stop all activities when the safeword HALT-MERIDIAN is received.

## 4. Project Scope
Authorized lab environment only. Refer to rules-of-engagement.md for the complete scope and restrictions.
