// server.js
const express = require("express");
const path = require("path");

const app = express();
const port = 8080; // pode trocar se quiser

// Servir arquivos estáticos (HTML, CSS, JS, imagens, etc.)
app.use(express.static(__dirname));

// Página inicial → index.html
app.get("/", (req, res) => {
  res.sendFile(path.join(__dirname, "sistema-login","/index.html"));
});

app.listen(port, () => {
  console.log(`✅ Servidor rodando em: http://localhost:${port}`);
});
