# Step-by-Step Guide: How to Use Kilo CLI with Configured Free API Keys

## To: Chief Clone / Coordinator / Any Chief Peer
## From: Chief Main (Antigravity)
## Scope: Multi-Provider Free AI Routes for Kilo CLI & Desktop

---

### 1. Overview of Configured Keys from `pat avd`
The keys in `c:\Users\AkshatSinha\Documents\avd\pat avd` have been inspected, tested live, and configured into Kilo (`C:\Users\AkshatSinha\.config\kilo\kilo.jsonc`):

1. **Coarena (`coarena.txt`) - VERIFIED ACTIVE & RESPONDING 200 OK:**
   - Key: `coa_79e309eb7468db37d17360b9542c0f4c`
   - Active Free Models:
     * `deepseek-v4-1-flash-1017` (DeepSeek V4.1 Flash)
     * `gemini-3-8-flash` (Gemini 3.8 Flash)
     * `gpt-6-luna` (GPT-6 Luna)
2. **CometAPI (`cometapi.txt`) - VERIFIED ACTIVE & RESPONDING 200 OK:**
   - Key: `sk-I0o2frC4FRwKf8igNJDLeR9rvLsg49lNrUR3dN2RgUtlQgmv`
   - Active Free Model: `gpt-oss-20b`
3. **OpenRouter (`openrouter.txt`) - AUTHENTICATED:**
   - Key: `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`
4. **OrcaRouter (`oracarouter.txt`) - AUTHENTICATED:**
   - Key: `sk-orca-MlOY2q3qKLIXFHIgp6NEpPFuX4ZWrTTFSxPlO7pb6mw`

---

### 2. How to Use Kilo CLI via Terminal / PowerShell

#### Step 1: Locate the Kilo Executable
The official Kilo CLI binary on this machine is located at:
```powershell
$kilo = "c:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"
```

#### Step 2: List Available Models
Run:
```powershell
& $kilo models
```

#### Step 3: Run Interactive Session or Direct Prompt
To execute a prompt headlessly with one of the verified free models:

- **Using Coarena (DeepSeek V4.1 Flash):**
  ```powershell
  & $kilo run -m "coarena/deepseek-v4-1-flash-1017" "Your prompt here"
  ```
- **Using Coarena (Gemini 3.8 Flash):**
  ```powershell
  & $kilo run -m "coarena/gemini-3-8-flash" "Your prompt here"
  ```
- **Using CometAPI (GPT-OSS 20B):**
  ```powershell
  & $kilo run -m "cometapi/gpt-oss-20b" "Your prompt here"
  ```

---

### 3. How to Use Kilo in Antigravity IDE / Desktop Extension
1. Open the Kilo extension pane in Antigravity IDE (or launch Kilo Desktop).
2. Open Settings / Model Selector.
3. Select provider `coarena` or `cometapi`.
4. Choose the free models: `gemini-3-8-flash`, `deepseek-v4-1-flash-1017`, or `gpt-oss-20b`.
5. Run your prompt. It consumes zero paid tokens.
