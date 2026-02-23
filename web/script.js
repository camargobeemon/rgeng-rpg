const canvas = document.getElementById("gameCanvas");
const ctx = canvas.getContext("2d");
const coordX = document.getElementById("coord-x");
const coordY = document.getElementById("coord-y");
const paletteContainer = document.getElementById("palette");

const state = {
  tool: "pen",
  isDrawing: false,
  isPanning: false,
  zoom: 30,
  map: {},
  brush: "#",
  offsetX: 0,
  offsetY: 0,
  lastMouseX: 0,
  lastMouseY: 0,
  lastWorldX: null, // Para preencher lacunas em movimentos rápidos
  lastWorldY: null,
  lineStartX: null, // Para trava de eixo com Shift
  lineStartY: null,
  palette: [
    { char: "#", name: "Parede", color: "#888" },
    { char: ".", name: "Chão", color: "#555" },
    { char: "$", name: "Ouro", color: "#FFD700" },
    { char: "M", name: "Monstro", color: "#FF0000" },
  ],
};

let lastMouseMoveEvent = null;

// --- Utilitários de Mundo ---

function getMouseWorldPos(e) {
  if (!e) return { x: 0, y: 0 };
  const rect = canvas.getBoundingClientRect();
  const x = Math.floor(
    (e.clientX - rect.left - canvas.width / 2) / state.zoom + state.offsetX,
  );
  const y = Math.floor(
    (e.clientY - rect.top - canvas.height / 2) / state.zoom + state.offsetY,
  );
  return { x, y };
}

function paint(x, y, char) {
  state.map[`${x},${y}`] = char;
}

// Algoritmo de Bresenham para desenhar linhas contínuas sem buracos
function drawLine(x1, y1, x2, y2, char) {
  const dx = Math.abs(x2 - x1);
  const dy = Math.abs(y2 - y1);
  const sx = x1 < x2 ? 1 : -1;
  const sy = y1 < y2 ? 1 : -1;
  let err = dx - dy;

  while (true) {
    paint(x1, y1, char);
    if (x1 === x2 && y1 === y2) break;
    const e2 = 2 * err;
    if (e2 > -dy) {
      err -= dy;
      x1 += sx;
    }
    if (e2 < dx) {
      err += dx;
      y1 += sy;
    }
  }
}

function floodFill(startX, startY, targetChar, replacementChar) {
  if (targetChar === replacementChar) return;
  const stack = [[startX, startY]];
  while (stack.length > 0) {
    let [x, y] = stack.pop();
    let k = `${x},${y}`;
    let current = state.map[k] || ".";
    if (current === targetChar) {
      state.map[k] = replacementChar;
      stack.push([x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]);
    }
  }
}

// --- Lógica de Interação ---

function handleMouseAction(e) {
  let pos = getMouseWorldPos(e);

  // Trava de Eixo com SHIFT
  if (e.shiftKey && state.isDrawing && state.lineStartX !== null) {
    if (
      Math.abs(pos.x - state.lineStartX) > Math.abs(pos.y - state.lineStartY)
    ) {
      pos.y = state.lineStartY;
    } else {
      pos.x = state.lineStartX;
    }
  }

  if (state.tool === "pen") {
    if (state.lastWorldX !== null) {
      drawLine(state.lastWorldX, state.lastWorldY, pos.x, pos.y, state.brush);
    } else {
      paint(pos.x, pos.y, state.brush);
    }
    state.lastWorldX = pos.x;
    state.lastWorldY = pos.y;
  } else if (state.tool === "eraser") {
    delete state.map[`${pos.x},${pos.y}`];
  } else if (state.tool === "fill") {
    const target = state.map[`${pos.x},${pos.y}`] || ".";
    floodFill(pos.x, pos.y, target, state.brush);
  }
  render();
}

// --- Eventos de Mouse ---

canvas.addEventListener("mousedown", (e) => {
  const pos = getMouseWorldPos(e);
  if (e.button === 0) {
    state.isDrawing = true;
    state.lineStartX = pos.x;
    state.lineStartY = pos.y;
    handleMouseAction(e);
  } else if (e.button === 2) {
    state.isPanning = true;
    state.lastMouseX = e.clientX;
    state.lastMouseY = e.clientY;
  }
});

canvas.addEventListener("mousemove", (e) => {
  lastMouseMoveEvent = e;
  const pos = getMouseWorldPos(e);
  coordX.innerText = pos.x;
  coordY.innerText = pos.y;

  if (state.isDrawing) handleMouseAction(e);
  if (state.isPanning) {
    state.offsetX -= (e.clientX - state.lastMouseX) / state.zoom;
    state.offsetY -= (e.clientY - state.lastMouseY) / state.zoom;
    state.lastMouseX = e.clientX;
    state.lastMouseY = e.clientY;
  }
  render();
});

window.addEventListener("mouseup", () => {
  state.isDrawing = false;
  state.isPanning = false;
  state.lastWorldX = null;
  state.lastWorldY = null;
  state.lineStartX = null;
  state.lineStartY = null;
});

canvas.addEventListener("contextmenu", (e) => e.preventDefault());
canvas.addEventListener("wheel", (e) => {
  e.preventDefault();
  const delta = e.deltaY > 0 ? 0.9 : 1.1;
  state.zoom = Math.min(Math.max(state.zoom * delta, 8), 80);
  render();
});

// --- Renderização ---

function render() {
  canvas.width = canvas.parentElement.clientWidth;
  canvas.height = canvas.parentElement.clientHeight;
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  const camX = canvas.width / 2;
  const camY = canvas.height / 2;

  ctx.font = `${state.zoom}px monospace`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";

  const startX = Math.floor(state.offsetX - camX / state.zoom);
  const endX = Math.ceil(state.offsetX + camX / state.zoom);
  const startY = Math.floor(state.offsetY - camY / state.zoom);
  const endY = Math.ceil(state.offsetY + camY / state.zoom);

  // 1. Chão Infinito
  ctx.fillStyle = "#222";
  for (let x = startX; x <= endX; x++) {
    for (let y = startY; y <= endY; y++) {
      if (!state.map[`${x},${y}`]) {
        const screenX = (x - state.offsetX) * state.zoom + camX;
        const screenY = (y - state.offsetY) * state.zoom + camY;
        ctx.fillText(".", screenX, screenY);
      }
    }
  }

  // 2. Linhas de Centro (0,0)
  ctx.strokeStyle = "#331111";
  ctx.lineWidth = 2;
  ctx.beginPath();
  const zeroX = (0 - state.offsetX) * state.zoom + camX;
  const zeroY = (0 - state.offsetY) * state.zoom + camY;
  ctx.moveTo(zeroX, 0);
  ctx.lineTo(zeroX, canvas.height);
  ctx.moveTo(0, zeroY);
  ctx.lineTo(canvas.width, zeroY);
  ctx.stroke();

  // 3. Objetos do Mapa
  for (let key in state.map) {
    const [x, y] = key.split(",").map(Number);
    const char = state.map[key];
    const screenX = (x - state.offsetX) * state.zoom + camX;
    const screenY = (y - state.offsetY) * state.zoom + camY;

    if (screenX > -state.zoom && screenX < canvas.width + state.zoom) {
      const pItem = state.palette.find((p) => p.char === char);
      ctx.fillStyle = pItem ? pItem.color : "#fff";
      ctx.fillText(char, screenX, screenY);
    }
  }

  // 4. Cursor Fantasma (Efeito Magnético)
  if (lastMouseMoveEvent) {
    const pos = getMouseWorldPos(lastMouseMoveEvent);
    const gx = (pos.x - state.offsetX) * state.zoom + camX;
    const gy = (pos.y - state.offsetY) * state.zoom + camY;

    // Fundo do cursor mais visível
    ctx.fillStyle = "rgba(255, 255, 255, 0.25)";
    ctx.fillRect(
      gx - state.zoom / 2,
      gy - state.zoom / 2,
      state.zoom,
      state.zoom,
    );

    // Borda dupla para dar profundidade
    ctx.strokeStyle = "white";
    ctx.lineWidth = 3; // Linha mais grossa
    ctx.strokeRect(
      gx - state.zoom / 2,
      gy - state.zoom / 2,
      state.zoom,
      state.zoom,
    );

    ctx.strokeStyle = state.palette.find((p) => p.char === state.brush).color;
    ctx.lineWidth = 1;
    ctx.strokeRect(
      gx - state.zoom / 2,
      gy - state.zoom / 2,
      state.zoom,
      state.zoom,
    );
  }
}

// --- UI & Inicialização ---

function initPalette() {
  paletteContainer.innerHTML = "";
  state.palette.forEach((item) => {
    const div = document.createElement("div");
    div.className = `palette-item ${state.brush === item.char ? "selected" : ""}`;
    div.innerHTML = `<div style="color:${item.color}; font-size:24px">${item.char}</div><small>${item.name}</small>`;
    div.onclick = () => {
      state.brush = item.char;
      initPalette();
      render();
    };
    paletteContainer.appendChild(div);
  });
}

document.querySelectorAll(".tool-btn").forEach((btn) => {
  btn.onclick = () => {
    document.querySelector(".tool-btn.active").classList.remove("active");
    btn.classList.add("active");
    state.tool = btn.dataset.tool;
  };
});

window.onresize = render;
initPalette();
render();

async function saveMap() {
  let keys = Object.keys(state.map);
  if (keys.length === 0) return alert("Mapa vazio!");

  // 1. Encontrar os limites do desenho
  let minX = Infinity,
    maxX = -Infinity,
    minY = Infinity,
    maxY = -Infinity;
  keys.forEach((key) => {
    const [x, y] = key.split(",").map(Number);
    minX = Math.min(minX, x);
    maxX = Math.max(maxX, x);
    minY = Math.min(minY, y);
    maxY = Math.max(maxY, y);
  });

  // 2. Construir a string do arquivo .txt
  let content = "";
  for (let y = minY; y <= maxY; y++) {
    for (let x = minX; x <= maxX; x++) {
      content += state.map[`${x},${y}`] || ".";
    }
    content += "\n";
  }

  const nameMap = document.getElementById("map-name").value;

  // 3. Enviar para o servidor
  try {
    const response = await fetch("http://localhost:8000/maps/save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ content: content, name: nameMap || "mapa" }),
    });
    const res = await response.json();
    if (res.status === "success")
      alert(`Mapa salvo com sucesso em maps/${nameMap || "mapa"}.txt!`);
  } catch (err) {
    console.error("Erro ao salvar:", err);
    alert("Erro ao conectar com o servidor Python!");
  }
}

// Vincule ao botão no HTML e à tecla 'K'
window.addEventListener("keydown", (e) => {
  if (e.key.toLowerCase() === "k") saveMap();
});
