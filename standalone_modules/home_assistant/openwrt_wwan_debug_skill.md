---
name: openwrt-wwan-nat-troubleshooter
description: Diagnoses and fixes OpenWrt wireless client (WWAN STA) internet forwarding failures where the router itself has internet access, but LAN clients cannot reach external IPs.
---

# OpenWrt WWAN Forwarding & NAT Diagnostic Skill

## When to Use This Skill
Trigger this workflow when an OpenWrt router configured as a Wi-Fi client (`sta` mode on `wwan`) can reach the internet internally (e.g., `ping openwrt.org` succeeds from the router), but devices connected to `lan` fail to ping external IP addresses (e.g., `ping 1.1.1.1` times out).

---

## Step 1: Isolate the Drop Point (Client -> Router -> Upstream)
Run these checks from a **LAN client** first:
1. Verify DHCP lease: Confirm IPv4 address is in the OpenWrt LAN subnet (e.g., `192.168.2.x`) and default gateway is OpenWrt (`192.168.2.1`).
2. Run `traceroute 1.1.1.1` (or `tracepath -n 1.1.1.1`):
   - **Fails at Hop 1 (`192.168.2.1`):** LAN Wi-Fi/bridge (`br-lan`) or client DHCP issue.
   - **Reaches Hop 1 (`192.168.2.1`), fails at Hop 2 (`* * *`):** OpenWrt forwarding, routing, or NAT/firewall issue. Proceed to Step 2.
   - **Reaches Hop 2 (`192.168.1.x`), fails at Hop 3 (`* * *`):** Upstream router/hotspot is blocking secondary routers (TTL filtering or client isolation).

---

## Step 2: Inspect OpenWrt State via SSH
SSH into OpenWrt (`ssh root@192.168.2.1`) and run the following diagnostic bundle:

```bash
# 1. Verify kernel IPv4 forwarding is enabled (must be 1)
sysctl net.ipv4.ip_forward

# 2. Check routing table (default 0.0.0.0/0 must point to wwan)
ip route show

# 3. Inspect network, wireless, and firewall UCI configs
uci show network
uci show wireless
uci show firewall

# 4. Inspect live nftables NAT chain (look for rules sitting ABOVE masquerade)
nft list chain inet fw4 srcnat_wan
```

---

## Step 3: Common Root Causes & Fixes

### Cause A: Rogue/Custom NAT Rule Bypassing Masquerade (Highest Priority Check)
* **Symptom:** `nft list chain inet fw4 srcnat_wan` shows an `accept` rule (such as `comment "!fw4: @nat[0]"`) positioned **above** `meta nfproto ipv4 masquerade` with incrementing packet counters. This sends untranslated `192.168.2.x` LAN IPs out over `wwan`, causing the upstream router to drop replies.
* **Fix:**
  ```bash
  uci delete firewall.@nat[0]
  uci commit firewall
  /etc/init.d/firewall restart
  ```

### Cause B: Subnet Collision Between `lan` and `wwan`
* **Symptom:** Both `lan` and `wwan` use `192.168.1.x/24`.
* **Fix:** Change `lan` to a distinct subnet (e.g., `192.168.2.1`):
  ```bash
  uci set network.lan.ipaddr='192.168.2.1'
  uci commit network
  /etc/init.d/network restart
  ```

### Cause C: Invalid Bridge Configuration or Zone Mismatch
* **Symptom:** `wwan` wireless interface is attached to both `lan` and `wwan`, `network.wwan.type='bridge'` or `network.wan.type='bridge'` is set, or masquerading is enabled on `lan` instead of `wan`.
* **Fix:**
  * Ensure `wireless.<sta_iface>.network='wwan'` (never `'lan wwan'`).
  * Ensure `wwan` is in the `wan` firewall zone (`firewall.@zone[1].network` includes `'wwan'`), `masq='1'` is set **only** on `wan`, and `masq` is removed from `lan`.
  * Remove stray bridge types from WAN interfaces (`uci delete network.wan.type`, `uci delete network.wan6.type`).

### Cause D: Upstream Hotspot / ISP Router TTL Filtering
* **Symptom:** `srcnat_wan` masquerade counters increment during `ping 1.1.1.1`, `traceroute` reaches Hop 2, and upstream is a mobile hotspot or strict ISP gateway.
* **Fix:** Rewrite outgoing TTL on the wireless client interface (`phy0-sta0`):
  ```bash
  nft add rule inet fw4 mangle_postrouting oifname "phy0-sta0" ip ttl set 65
  ```
