const express = require("express");
const path = require("path");

const app = express();
const port = 8080;

// Define o diretório de arquivos estáticos
app.use(express.static(path.join(__dirname, "public", "sistema-login")));

// Rota principal
app.get("/", (req, res) => {
  res.sendFile(path.join(__dirname, "public", "sistema-login", "index.html"));
});

app.listen(port, () => {
  console.log(`✅ Servidor rodando em: http://localhost:${port}`);
});
