# Static Events Dashboard — nginx serves index.html + fluro_events.json + logo
FROM nginx:1.27-alpine

COPY index.html \
     fluro_events.json \
     abba-pater-logo.png \
     /usr/share/nginx/html/

# Optional SPA-style paths and gzip for JSON
COPY nginx-dashboard.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
