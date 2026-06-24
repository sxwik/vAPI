# vAPI: The Virtual API Gateway

vAPI is a local-first, privacy-focused proxy for your AI provider API keys. 

Instead of copying and pasting your real OpenAI or Gemini API keys into random open-source tools, scripts, and local applications, you store your real keys in vAPI's encrypted SQLite vault. Then, you generate unlimited **Virtual Keys** (`vapi-sk-...`) that you can hand out to your apps.

If an application leaks a key, you simply revoke that specific Virtual Key from the vAPI dashboard. Your real provider key is never exposed.

## Architecture

```mermaid
sequenceDiagram
    participant App as Client Application
    participant Gateway as vAPI Gateway
    participant Vault as SQLite Vault
    participant Provider as Upstream API (Gemini/OpenAI)

    App->>Gateway: POST /v1beta/models/...
    Note right of App: Authorization: Bearer vapi-sk-123...
    
    Gateway->>Vault: Look up vapi-sk-123
    Vault-->>Gateway: Return Provider ID & Restrictions
    
    Gateway->>Vault: Fetch Provider AES-256 Key
    Vault-->>Gateway: Return Encrypted API Key
    
    Gateway->>Gateway: Decrypt Real API Key
    Gateway->>Gateway: Verify Model Restrictions
    
    Gateway->>Provider: Forward Request
    Note left of Provider: Authorization: Bearer real_api_key
    
    Provider-->>Gateway: Streaming Response
    Gateway-->>App: Proxied Streaming Response
    
    Gateway->>Vault: Log Request Asynchronously
```

## Features

- **Wildcard Proxying**: Any model, any endpoint, perfectly passed through to the upstream provider (supports streaming!).
- **Multi-Provider Support**: Out-of-the-box support for Gemini and OpenAI.
- **Model Restrictions**: Lock a Virtual Key down to specific models (e.g., prevent a script from using expensive `gemini-1.5-pro` when it should only use `flash`).
- **Comprehensive Auditing**: Filterable usage logs for every single request, including timestamp, endpoint, HTTP status, and latency.
- **System Diagnostics**: Built-in network reachability and health checks.
- **AES-256 Encryption**: Real keys are encrypted at rest.
- **Resilient**: Automatic 3-retry loops with exponential backoff for transient provider errors (502, 503, 429).

---

## 💻 Local Setup (Desktop UI + Gateway)

vAPI comes with a professional, dense Desktop Client built in PySide6 to manage your keys, monitor usage, and run diagnostics.

### Prerequisites
- Python 3.11+
- Windows/Linux/macOS

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/vAPI.git
   cd vAPI
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python main.py
   ```
   This will automatically initialize the database, start the FastAPI proxy gateway on port `8000`, and launch the Desktop UI.

---

## 🐳 Docker Setup (Headless Gateway)

If you want to run vAPI on a server, NAS, or permanently in the background without the GUI, use Docker.

1. **Start the container**
   ```bash
   docker compose up -d
   ```

2. **Volumes**
   - The SQLite database (`vapi.db`) and encryption keys (`.env`) are automatically mapped to your local directory so your configuration survives container restarts.

3. *(Optional)* To manage your keys while the Docker container is running, you can run `python main.py` locally and turn off "Auto-start Gateway" in the Settings tab, pointing the UI at the same `vapi.db` file.

---

## 🔌 How to use Virtual Keys

Once you've created a provider (e.g., Gemini) and generated a Virtual Key (e.g., `vapi-sk-123...`), you just point your applications at `http://127.0.0.1:8000`.

### Python (google-genai SDK)

```python
from google import genai

client = genai.Client(
    api_key="vapi-sk-1234abcd...", # Your Virtual Key
    http_options={
        "base_url": "http://127.0.0.1:8000" # Point at vAPI!
    }
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello world"
)
print(response.text)
```

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    api_key="vapi-sk-1234abcd...", # Your Virtual Key
    base_url="http://127.0.0.1:8000/v1" # Point at vAPI!
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello world"}]
)
print(response.choices[0].message.content)
```

## Security Note
vAPI uses `cryptography.fernet` for symmetric AES-256 encryption. Keep your `.env` file secure. Do not commit `.env` or `vapi.db` to version control.
