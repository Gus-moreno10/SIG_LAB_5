// Crear mapa centrado en La Paz
const mapa = L.map("mapa").setView([-16.4897, -68.1193], 13);

// Capa base OpenStreetMap
L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
  maxZoom: 19,
  attribution: "&copy; OpenStreetMap contributors"
}).addTo(mapa);

// Arreglo para guardar coordenadas
let coordenadas = [];

// Capturar elementos HTML
const lista = document.getElementById("listaCoordenadas");
const botonGuardar = document.getElementById("guardarBD");
const botonPDF = document.getElementById("reportePDF");

// Evento click sobre el mapa
mapa.on("click", function(e) {

  // Obtener latitud y longitud
  const lat = e.latlng.lat;
  const lng = e.latlng.lng;

  // Crear marcador
  L.marker([lat, lng])
    .addTo(mapa)
    .bindPopup(
      `Latitud: ${lat.toFixed(6)}<br>Longitud: ${lng.toFixed(6)}`
    )
    .openPopup();

  // Guardar coordenada en arreglo
  coordenadas.push({ lat, lng });

  // Mostrar en lista
  const item = document.createElement("li");

  item.textContent =
    `Latitud: ${lat.toFixed(6)} | Longitud: ${lng.toFixed(6)}`;

  lista.appendChild(item);
});

// Botón guardar en BD
botonGuardar.addEventListener("click", function() {
  fetch("/guardar", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify(coordenadas)
  })
  .then(res => res.json())
  .then(data => alert(data.mensaje));
});

// Botón generar PDF
botonPDF.addEventListener("click", function() {
  window.location.href = "/pdf";
});