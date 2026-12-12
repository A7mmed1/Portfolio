# Ahmmed Mohammed • Cloud portfolio

Run from cloud/ with Python 3.9+. Only publish public/, never the repository root.

    python3 build.py
    python3 -m http.server 8080 --directory public --bind 127.0.0.1

Preview builds disable indexing. Build for https://ahmmedmohammed.ca with the following commands.

    python3 build.py --production
    sudo mkdir -p /srv/ahmmed
    sudo cp -R public/. /srv/ahmmed/

## Linode with Caddy

Use a Linux host with Caddy installed and TCP 80 and 443 reachable. Add this block to the existing Caddyfile. Preserve other sites.

    www.ahmmedmohammed.ca {
        redir https://ahmmedmohammed.ca{uri} permanent
    }

    ahmmedmohammed.ca {
        root * /srv/ahmmed
        encode gzip
        file_server
    }

Validate with sudo caddy validate --config /etc/caddy/Caddyfile and reload with sudo systemctl reload caddy after validation succeeds.

At the authoritative DNS provider, point the apex A record and www A record at Linode's public IPv4. Check for existing websites and conflicting IPv6 records before cutover. Preserve mail records. Verify HTTPS, the three project links, robots.txt and sitemap.xml. Submit the sitemap in Google Search Console and Bing Webmaster Tools. Rebuild and copy after content edits.
