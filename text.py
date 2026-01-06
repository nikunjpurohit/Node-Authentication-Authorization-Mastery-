npm install express@4 mongoose dotenv zod bcryptjs cookie-parser jsonwebtoken

npm install -D typescript ts-node-dev @types/node @types/express @types/bcryptjs @types/cookie-parser @types/jsonwebtoken

{
  "compilerOptions": {
    "target": "ES2019",
    "module": "commonjs",
    "rootDir": "src",
    "outDir": "dist",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true
  },
  "include": ["src"]
}


"dev": "ts-node-dev --respawn --transpile-only src/server.ts",
"build": "tsc",
"start": "node dist/server.js"
