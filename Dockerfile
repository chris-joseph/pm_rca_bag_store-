FROM nginx:alpine

# Remove default boilerplate
RUN rm -rf /usr/share/nginx/html/*

# Copy production Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy interactive prototype files directly into web root
COPY prototype/ /usr/share/nginx/html/

# Expose HTTP port 80
EXPOSE 80

# Healthcheck targeting IPv4 loopback directly with 5s start period
HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://127.0.0.1/ || exit 1

CMD ["nginx", "-g", "daemon off;"]
