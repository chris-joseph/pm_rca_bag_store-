FROM nginx:alpine

# Remove default boilerplate
RUN rm -rf /usr/share/nginx/html/*

# Copy production Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy interactive prototype files directly into web root
COPY prototype/ /usr/share/nginx/html/

# Expose HTTP port 80
EXPOSE 80

# Healthcheck to verify container health on Coolify Linux VPS
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost/ || exit 1

CMD ["nginx", "-g", "daemon off;"]
