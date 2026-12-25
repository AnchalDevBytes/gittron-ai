
FROM node:22-alpine

WORKDIR /app

# Copy dependency manifests
COPY package*.json ./

# Install dependencies
RUN npm ci

# Copy application source
COPY . .

EXPOSE 3000

# Run Next.js development server
CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0"]
