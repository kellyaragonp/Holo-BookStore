function iniciarScroll(containerId) {
  const box = document.getElementById(containerId);
  const content = box.querySelector('.scroll-content');
  const items = content.querySelectorAll('p');

  let current = 0;

  setInterval(() => {
    current++;
    if (current >= items.length) {
      current = 0;
    }
    content.style.transform = `translateY(-${current * 80}px)`;
  }, 3000); 
}

iniciarScroll('trivia-box');
iniciarScroll('curiosidades-box');

//carrusel de libros recomendados
function iniciarSlider(libros) {
  let indiceActual = 0;

  function cambiarLibro(direccion) {
    indiceActual += direccion;
    if (indiceActual < 0) indiceActual = libros.length - 1;
    if (indiceActual >= libros.length) indiceActual = 0;

    const libro = libros[indiceActual];
    document.getElementById("portadaLibro").src = "/static/imagenes/" + libro[5];
    document.getElementById("tituloLibro").textContent = libro[1] + " - " + libro[2];
  }

  //eventos al carrusel
  const btnIzquierda = document.querySelector(".nav.left");
  const btnDerecha = document.querySelector(".nav.right");

  if (btnIzquierda && btnDerecha) {
    btnIzquierda.addEventListener("click", () => cambiarLibro(-1));
    btnDerecha.addEventListener("click", () => cambiarLibro(1));
  }
  // automatico
  setInterval(() => {
    cambiarLibro(1);
  }, 5000);
}

// mostrar/ocultar logo
document.addEventListener("DOMContentLoaded", function () {
  const navbar = document.getElementById("menu");
  const encabezado = document.querySelector(".Encabezado");

  if (!navbar || !encabezado) return;

  window.addEventListener("scroll", function () {
    const scrollY = window.scrollY;

    if (scrollY > 100) {
      navbar.classList.add("scrolled");
      encabezado.classList.add("ocultar-header");
    } else {
      navbar.classList.remove("scrolled");
      encabezado.classList.remove("ocultar-header");
    }
  });
});
// Carrito de compras
// --------------------
// Carrito de compras
// --------------------
let carrito = [];

// Agregar producto al carrito
function agregarAlCarrito(id, titulo, precio) {
  const existente = carrito.find(item => item.id === id);

  if (existente) {
    existente.cantidad += 1;
  } else {
    carrito.push({
      id: id,
      titulo: titulo,
      precio: precio,
      cantidad: 1
    });
  }

  actualizarContador();
  renderizarCarrito();
  console.log("Carrito:", carrito);
}

// Disminuir cantidad
function disminuirCantidad(id) {
  const producto = carrito.find(item => item.id === id);

  if (producto) {
    producto.cantidad -= 1;
    if (producto.cantidad <= 0) {
      eliminarDelCarrito(id);
    } else {
      actualizarContador();
      renderizarCarrito();
    }
  }
}

// Aumentar cantidad
function aumentarCantidad(id) {
  const producto = carrito.find(item => item.id === id);
  if (producto) {
    producto.cantidad += 1;
    actualizarContador();
    renderizarCarrito();
  }
}

// Eliminar producto
function eliminarDelCarrito(id) {
  carrito = carrito.filter(item => item.id !== id);
  actualizarContador();
  renderizarCarrito();
}

// Actualiza el contador visual del carrito
function actualizarContador() {
  const contador = document.querySelector(".contador-carrito");
  const totalItems = carrito.reduce((sum, item) => sum + item.cantidad, 0);
  if (contador) {
    contador.textContent = totalItems;
  }
}

// Renderiza el contenido del carrito dentro del modal
function renderizarCarrito() {
  const contenedor = document.getElementById("contenidoCarrito");
  contenedor.innerHTML = "";

  if (carrito.length === 0) {
    contenedor.innerHTML = "<p class='text-center'>El carrito está vacío.</p>";
    return;
  }

  let total = 0;

  carrito.forEach(item => {
    const subtotal = item.precio * item.cantidad;
    total += subtotal;

    const productoHTML = `
      <div class="card mb-2">
        <div class="card-body d-flex justify-content-between align-items-center">
          <div>
            <h6 class="mb-1">${item.titulo}</h6>
            <small>$${item.precio.toLocaleString()} x ${item.cantidad}</small><br>

            <div class="mt-2">
              <button class="btn btn-sm btn-outline-secondary" onclick="disminuirCantidad(${item.id})">-</button>
              <button class="btn btn-sm btn-outline-secondary" onclick="aumentarCantidad(${item.id})">+</button>
              <button class="btn btn-sm btn-outline-danger" onclick="eliminarDelCarrito(${item.id})">Eliminar</button>
            </div>
          </div>

          <div>
            <span class="badge bg-primary rounded-pill">
              $${subtotal.toLocaleString()}
            </span>
          </div>
        </div>
      </div>
    `;
    contenedor.innerHTML += productoHTML;
  });

  // Mostrar total
  contenedor.innerHTML += `
    <div class="text-end mt-3">
      <strong>Total: $${total.toLocaleString()}</strong>
    </div>
  `;
}



