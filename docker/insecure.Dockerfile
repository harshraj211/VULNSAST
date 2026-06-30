# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
FROM node:latest
WORKDIR /root/app
COPY . .
RUN npm install --unsafe-perm
USER root
EXPOSE 3000
CMD ["npm", "start"]
