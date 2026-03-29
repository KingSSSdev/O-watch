// ========== CAROUSEL HERO (Image-wrapper) ==========
let currentIndex = 0;
const wrappers = document.querySelectorAll('.image-wrapper');

function updateCarousel() {
  wrappers.forEach((wrapper, index) => {
    wrapper.classList.remove('center', 'top', 'bottom');

    const positionIndex =
      (index - currentIndex + wrappers.length) % wrappers.length;

    if (positionIndex === 0) wrapper.classList.add('center');
    if (positionIndex === 1) wrapper.classList.add('top');
    if (positionIndex === 2) wrapper.classList.add('bottom');
  });
}

function nextSlide() {
  currentIndex = (currentIndex + 1) % wrappers.length;
  updateCarousel();
}

updateCarousel();
setInterval(nextSlide, 5000);

// ========== BANNER CAROUSEL FUNCTIONALITY ==========
let currentSlide = 0;
const slides = document.querySelectorAll('.banner-slide');
const totalSlides = slides.length;
const container = document.getElementById('carousel-container');
const dotsContainer = document.getElementById('carousel-dots');

// Créer les points de navigation
function createDots() {
  if (!dotsContainer) return;
  for (let i = 0; i < totalSlides; i++) {
    const dot = document.createElement('div');
    dot.className = 'dot';
    if (i === 0) dot.classList.add('active');
    dot.onclick = () => goToSlide(i);
    dotsContainer.appendChild(dot);
  }
}

// Aller à une slide spécifique
function goToSlide(index) {
  currentSlide = index;
  updateBannerCarousel();
}

// Déplacer le carousel
function moveSlide(direction) {
  currentSlide += direction;
  
  // Boucle infinie
  if (currentSlide >= totalSlides) {
    currentSlide = 0;
  } else if (currentSlide < 0) {
    currentSlide = totalSlides - 1;
  }
  
  updateBannerCarousel();
}

// Mettre à jour l'affichage
function updateBannerCarousel() {
  // Déplacer le container
  if (!container) return;
  
  if (window.matchMedia('(min-width: 769px)').matches) {
    const offset = -currentSlide * 100;
    container.style.transform = `translateX(${offset}%)`;
  } else {
    const offset = -currentSlide * 75;
    container.style.transform = `translateX(${offset}%)`;
  }
  
  // Mettre à jour les dots
  const dots = document.querySelectorAll('.dot');
  dots.forEach((dot, index) => {
    dot.classList.toggle('active', index === currentSlide);
  });
}

// Auto-play
function autoPlay() {
  moveSlide(1);
}

// Navigation au clavier
document.addEventListener('keydown', (e) => {
  if (e.key === 'ArrowLeft') moveSlide(-1);
  if (e.key === 'ArrowRight') moveSlide(1);
});

// Pause auto-play au survol
const carousel = document.querySelector('.banner-carousel');
let autoPlayInterval;

if (carousel) {
  autoPlayInterval = setInterval(autoPlay, 5000);

  carousel.addEventListener('mouseenter', () => {
    clearInterval(autoPlayInterval);
  });

  carousel.addEventListener('mouseleave', () => {
    autoPlayInterval = setInterval(autoPlay, 5000);
  });

  // Support tactile mobile
  let touchStartX = 0;
  let touchEndX = 0;

  carousel.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].screenX;
  });

  carousel.addEventListener('touchend', (e) => {
    touchEndX = e.changedTouches[0].screenX;
    handleSwipe();
  });
}

function handleSwipe() {
  if (touchEndX < touchStartX - 50) moveSlide(1); // Swipe left
  if (touchEndX > touchStartX + 50) moveSlide(-1); // Swipe right
}

// Initialiser
createDots();

// ========== MENU BURGER ==========
const burgerMenu = document.querySelector('.burger-menu');
const navList = document.querySelector('.nav-list');

if (burgerMenu && navList) {
  burgerMenu.addEventListener('click', () => {
    burgerMenu.classList.toggle('active');
    navList.classList.toggle('active');
  });

  // Fermer le menu quand on clique sur un lien
  const navLinks = navList.querySelectorAll('a');
  navLinks.forEach(link => {
    link.addEventListener('click', () => {
      burgerMenu.classList.remove('active');
      navList.classList.remove('active');
    });
  });
}

// // Mettre à jour le compteur du panier

// function updateCartCount() {
//     fetch(CART_COUNT_URL)
//         .then(response => response.json())
//         .then(data => {
//             document.getElementById('cart-count').textContent = data.count;
//         });
// }

// // Mettre à jour au chargement de la page
// updateCartCount();

function updateCartCount() {
    fetch(CART_COUNT_URL)
        .then(response => {
            if (!response.ok) throw new Error("Erreur serveur");
            return response.json();
        })
        .then(data => {
            const el = document.getElementById('cart-count');
            if (el) el.textContent = data.count;
        })
        .catch(error => {
            console.error("Erreur panier :", error);
        });
}

document.addEventListener("DOMContentLoaded", updateCartCount);
