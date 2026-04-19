# Web Security Fundamentals

## Why Web Security Matters

Web applications are constantly exposed to threats. Every application that accepts user input, stores data, or communicates over a network is a potential target. Security is not an optional feature — it is a fundamental requirement for any system that handles user data or business operations.

The consequences of security failures include data breaches, financial loss, legal liability, and reputational damage. Modern regulations like GDPR and SOC 2 make security a legal obligation, not just a best practice.

## HTTPS and Transport Security

HTTPS (HTTP Secure) encrypts all data transmitted between the client and server using TLS (Transport Layer Security). Without HTTPS, every piece of data — including passwords, session tokens, and personal information — travels across the network in plain text, readable by anyone who can intercept the traffic.

TLS works through a handshake process: the client and server negotiate encryption parameters, verify the server's identity through a digital certificate, and establish a shared session key for symmetric encryption. This process happens automatically before any application data is exchanged.

All modern web applications must use HTTPS. Browsers now mark HTTP sites as "Not Secure," and many APIs refuse to operate over unencrypted connections. Let's Encrypt provides free TLS certificates, removing cost as a barrier.

## SQL Injection

SQL injection is one of the oldest and most dangerous web vulnerabilities. It occurs when user input is directly concatenated into SQL queries without sanitization, allowing an attacker to execute arbitrary database commands.

Example of vulnerable code:

```python
query = f"SELECT * FROM users WHERE name = '{user_input}'"
```

If `user_input` contains `'; DROP TABLE users; --`, the database will execute the destructive command. This is why raw string concatenation in SQL queries is considered a critical security flaw.

The defense is parameterized queries (also called prepared statements), where user input is passed as parameters rather than concatenated into the query string:

```python
cursor.execute("SELECT * FROM users WHERE name = ?", (user_input,))
```

The database engine treats the parameter as a literal value, not as executable SQL, completely neutralizing the injection attack.

## Cross-Site Scripting (XSS)

Cross-Site Scripting (XSS) attacks inject malicious JavaScript into web pages viewed by other users. The attacker's script runs in the victim's browser with full access to the page, cookies, and session data.

There are three main types:

**Stored XSS** — Malicious script is permanently stored on the server (e.g., in a forum post or user profile). Every user who views the page executes the script.

**Reflected XSS** — The script is embedded in a URL or form submission and reflected back in the server's response. Requires tricking the victim into clicking a crafted link.

**DOM-based XSS** — The vulnerability exists entirely in client-side JavaScript that processes user input unsafely, without any server involvement.

Defenses include output encoding (escaping HTML special characters), Content Security Policy (CSP) headers, and input validation.

## Cross-Site Request Forgery (CSRF)

CSRF attacks trick a user's browser into making unintended requests to a web application where the user is already authenticated. Because browsers automatically attach cookies to requests, the server cannot distinguish between legitimate and forged requests.

Example: an attacker places an image tag on a malicious page:

```html
<img src="https://bank.com/transfer?to=attacker&amount=1000" />
```

If the user is logged into their bank, the browser sends the request with valid session cookies, executing the transfer.

Defenses include CSRF tokens (unique, unpredictable values tied to the user's session), SameSite cookie attributes, and requiring re-authentication for sensitive actions.

## Authentication Best Practices

Authentication verifies that a user is who they claim to be. Poor authentication is the root cause of many security breaches.

**Password hashing** — Never store passwords in plain text. Use bcrypt, scrypt, or Argon2 to hash passwords with a unique salt per user. These algorithms are deliberately slow, making brute-force attacks impractical.

**Multi-factor authentication (MFA)** — Require a second verification factor beyond the password: a time-based code (TOTP), SMS code, or hardware key. MFA dramatically reduces the impact of stolen passwords.

**Session management** — Use secure, HttpOnly, SameSite cookies for session tokens. Set reasonable expiration times and invalidate sessions on logout.

**Rate limiting** — Limit login attempts to prevent brute-force attacks. Lock accounts temporarily after repeated failures.

## Authorization and Access Control

Authorization determines what an authenticated user is allowed to do. The principle of least privilege dictates that users should have only the minimum permissions necessary to perform their tasks.

Common models include Role-Based Access Control (RBAC), where permissions are assigned to roles rather than individual users, and Attribute-Based Access Control (ABAC), which evaluates policies based on user attributes, resource attributes, and environmental conditions.

Always enforce authorization on the server side. Client-side checks (hiding buttons, disabling forms) are user experience features, not security controls — they can be trivially bypassed.

## Input Validation

Every piece of data that enters your application from an external source must be validated. This includes form fields, URL parameters, HTTP headers, file uploads, and API request bodies.

Validation should be performed on the server side, even if client-side validation exists. Client-side checks improve user experience but provide zero security — they can be bypassed by sending requests directly to the server.

Validation strategies include whitelist validation (allowing only known-good patterns), type checking, length limits, and format enforcement using regular expressions.

## Security Headers

HTTP security headers instruct the browser to enable built-in security features:

- **Content-Security-Policy (CSP)** — Controls which resources the browser is allowed to load, preventing XSS and data injection attacks.
- **X-Content-Type-Options: nosniff** — Prevents the browser from guessing content types, blocking MIME-type confusion attacks.
- **X-Frame-Options: DENY** — Prevents the page from being embedded in iframes, blocking clickjacking attacks.
- **Strict-Transport-Security (HSTS)** — Forces the browser to always use HTTPS for the domain, even if the user types HTTP.
