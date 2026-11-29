# 🚀 Coolify Linux VPS Deployment Guide

This guide walks you through deploying the **Breltz Bags × Hawky Prototype** onto your **Coolify Linux VPS** instance using this public GitHub repository.

**Repository URL:** `https://github.com/chris-joseph/pm_rca_bag_store-.git`

---

## 📋 Architecture Overview

Coolify is a self-hosted PaaS alternative to Heroku/Vercel that manages Docker containers, automated Traefik reverse-proxy routing, and Let's Encrypt SSL certificates on your Linux VPS.

```mermaid
flowchart LR
    GITHUB["GitHub Public Repo<br/>pm_rca_bag_store-"] -->|Webhook / Git Clone| COOLIFY["Coolify Engine<br/>(Linux VPS)"]
    COOLIFY -->|Builds| DOCKER["Alpine Nginx Container<br/>(Port 80 • Gzip Enabled)"]
    COOLIFY -->|Configures| TRAEFIK["Traefik Reverse Proxy<br/>(Auto SSL via Let's Encrypt)"]
    TRAEFIK -->|Serves over HTTPS| USER["End User / Browser<br/>https://your-domain.com"]
```

---

## 🛠️ Step-by-Step Deployment Instructions

### Step 1: Open Your Coolify Dashboard
1. Log in to your Coolify instance (e.g. `http://<your-vps-ip>:8000` or `https://coolify.yourdomain.com`).
2. Navigate to **Projects** $\rightarrow$ Click **+ Add Project** (or select an existing project).
3. Select an **Environment** (e.g. `production`).

---

### Step 2: Add New Resource (Public Application)
1. Click **+ New Resource**.
2. Select **Application**.
3. Choose **Public Repository** (since `https://github.com/chris-joseph/pm_rca_bag_store-.git` is a public repository, you do **not** need to create deploy keys or configure SSH credentials).
4. Enter the repository details:
   - **Repository URL**: `https://github.com/chris-joseph/pm_rca_bag_store-.git`
   - **Branch**: `main`
5. Click **Save** / **Continue**.

---

### Step 3: Configure Build Pack & Ports
Coolify will inspect the repository:
1. **Build Pack**: Ensure **Dockerfile** is selected (Coolify automatically detects the `Dockerfile` at the root of this repo).
2. **Ports Exposes**: Set to **`80`** (Nginx container listens internally on port 80).
3. **Healthcheck**: Coolify will automatically recognize the healthcheck defined in the `Dockerfile`:
   ```bash
   wget --no-verbose --tries=1 --spider http://127.0.0.1/ || exit 1
   ```
   *(Queries IPv4 loopback directly with a 5-second start period, ensuring it passes on Attempt 1 without IPv6 resolution conflicts)*.

---

### Step 4: Configure Custom Subdomain & Automatic SSL
1. **DNS Setup**:
   - In your domain registrar (Namecheap, Cloudflare, GoDaddy, etc.), create an **`A` Record**:
     - **Host / Name**: `bags` (or whatever subdomain you prefer, e.g. `hawky`, `prototype`)
     - **Value / IPv4 Address**: `<your-vps-ip>`
     - **TTL**: Auto or 300 seconds
2. **Coolify Domain Entry**:
   - In the **General** settings tab of your application in Coolify:
     - **Domains**: Enter your full HTTPS subdomain, for example:
       `https://bags.yourdomain.com` (or `https://hawky.yourdomain.com`).
3. **Catch-All Subdomain Routing**:
   - The container's `nginx.conf` is configured with `server_name _;` (wildcard catch-all). It accepts any subdomain Host header forwarded by Traefik.
4. **Automatic SSL**:
   - Coolify's built-in Traefik reverse proxy will automatically provision a free **Let's Encrypt SSL certificate** and route all incoming traffic over port 443 to container port 80.

---

### Step 5: Deploy the Application
1. Click the **Deploy** button at the top-right of the Coolify interface.
2. Watch the live build logs. The container will build in approximately **3 to 5 seconds** because the Alpine Nginx image is lightweight with zero heavy compilation steps.
3. Once the build finishes and status displays **Healthy (Running)**, visit your domain:
   - You will see the **Hawky Breltz Prototype** with all 3 interactive views live!

---

### Step 6: (Optional) Set Up Automatic Deploy Webhook
To have Coolify automatically redeploy whenever you push commits to GitHub:
1. In Coolify, go to the **Webhooks** section of your application and copy the **Deploy Webhook URL**.
2. Open your GitHub repository: `https://github.com/chris-joseph/pm_rca_bag_store-` $\rightarrow$ **Settings** $\rightarrow$ **Webhooks** $\rightarrow$ **Add webhook**.
3. Paste the URL into **Payload URL**, set **Content type** to `application/json`, select **Just the push event**, and click **Add webhook**.
4. Any future `git push origin main` will trigger an immediate, zero-downtime redeployment on your VPS!

---

## 💻 Local Testing Alternative (Docker Compose)

If you wish to test the container locally on your own machine before checking the VPS:

```bash
# Clone the repository
git clone https://github.com/chris-joseph/pm_rca_bag_store-.git
cd pm_rca_bag_store-

# Launch the container locally on port 8080
docker compose up -d

# Open in browser:
# http://localhost:8080
```
