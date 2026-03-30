import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "path";

// https://vitejs.dev/config/
export default defineConfig(() => {
  return {
    server: {
      host: process.env.HOSTNAME || "0.0.0.0",
      port: Number(process.env.PORT || "3000"),
      cors: true,
      hmr: {
        overlay: false,
      },
      proxy: {
        '/api': {
          target: process.env.VITE_PHT_API_URL || "http://localhost:8000",
          changeOrigin: true,
          secure: true,
          rewrite: (path) => path.replace(/^\/api/, ''),
        },
      },
    },
    plugins: [react()],
    resolve: {
      alias: {
        "@": path.resolve(__dirname, "./src"),
      },
    },
  };
});
