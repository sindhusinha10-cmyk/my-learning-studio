# Mobile Access

Using Learning Studio from your phone while the server keeps running on your PC.

The server binds loopback only (`127.0.0.1`) on port `8089` (override with `--port` or `LEARNING_STUDIO_PORT`), so your phone cannot reach it directly. Put an HTTPS front door in front of it with one of the options below.

## Option 1: Tailscale Serve (recommended)

Private by default: only devices on your own tailnet can reach it.

1. Install Tailscale on the PC and on the phone, signed into the same tailnet.
2. With the server running on the PC, start the HTTPS front door:

   ```
   tailscale serve --bg http://127.0.0.1:8089
   ```

3. On the phone, open the HTTPS URL Tailscale prints (like `https://<pc-name>.<tailnet>.ts.net`).

Useful commands: `tailscale serve status` to see what is served, `tailscale serve reset` to stop. Tailscale issues the HTTPS certificate for you.

## Option 2: Cloudflare Tunnel

For a stable hostname, or when Tailscale is not an option.

- Quick tunnel (random URL, no account):

  ```
  cloudflared tunnel --url http://127.0.0.1:8089
  ```

- Named tunnel with a fixed hostname: configure the tunnel in the Cloudflare dashboard and put Cloudflare Access in front of it so only you can log in.

Treat a quick-tunnel URL as public: anyone with the link can reach it unless Access or `STEP0_PASSWORD` is enabled.

## Why HTTPS is required

- PWA install (web manifest + service worker) only works in a secure context.
- The clipboard API, used for 1-tap prompt copy, only works in a secure context.
- Camera capture for uploads (`getUserMedia`) requires HTTPS; the plain file picker works without it.

`http://localhost` on the PC is exempt from these rules; a phone hitting your PC's IP over plain HTTP is not.

## Install as an app (PWA)

The frontend ships a web manifest and a service worker, so it installs like a native app with a cached shell.

- Android (Chrome): menu, then "Install app" (or "Add to Home screen").
- iOS (Safari): Share, then "Add to Home Screen". It opens full-screen from the icon.

## Optional LAN fallback (no Tailscale)

The server binds `127.0.0.1` by default. To reach it from a phone on the same network:

```
STEP0_PASSWORD=<your pin> py server.py --host 0.0.0.0
```

then open `http://<pc-ip>:8089` on the phone and sign in with username `owner` and that password.

The server refuses to start on any non-loopback address without `STEP0_PASSWORD` set, so a LAN bind cannot happen unguarded.

WARNING: exposing the port on your LAN means anyone on that network can reach the app. Before doing this:

- Set `STEP0_PASSWORD` (enables HTTP Basic auth, username `owner`). Required for `--host`.
- Keep the Vault gate: sensitive values stay locked until you unlock the Vault on the phone with its password.

Never expose the server on a shared or public network without both gates.

## Security notes

- The Vault decrypts only in the PC's RAM. Keys never leave the PC; the phone shows masked previews.
- The Vault auto-locks after 30 minutes of inactivity (`LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS`, default `1800` seconds).
- Wrong vault password returns HTTP 401. Five failed attempts within 60 seconds return HTTP 429 (rate limited).
- Without `STEP0_PASSWORD` the app is a trusted/private preview only, not safe on an open network.
- Prefer Tailscale Serve: it is private to your tailnet by default and needs no port forwarding.
