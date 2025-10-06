// Mobile nav toggle
const navToggle = document.querySelector('.nav-toggle');
const siteNav = document.getElementById('primary-nav');
if (navToggle && siteNav) {
  navToggle.addEventListener('click', () => {
    const isOpen = siteNav.classList.toggle('open');
    navToggle.setAttribute('aria-expanded', String(isOpen));
  });
}

// Footer year
const yearEl = document.getElementById('year');
if (yearEl) yearEl.textContent = String(new Date().getFullYear());

// Contact form validation
const form = document.getElementById('contactForm');
if (form) {
  form.addEventListener('submit', (e) => {
    const firstName = /** @type {HTMLInputElement} */(document.getElementById('firstName'));
    const lastName = /** @type {HTMLInputElement} */(document.getElementById('lastName'));
    const email = /** @type {HTMLInputElement} */(document.getElementById('email'));
    const password = /** @type {HTMLInputElement} */(document.getElementById('password'));
    const confirmPassword = /** @type {HTMLInputElement} */(document.getElementById('confirmPassword'));

    const firstNameError = document.getElementById('firstNameError');
    const lastNameError = document.getElementById('lastNameError');
    const emailError = document.getElementById('emailError');
    const passwordError = document.getElementById('passwordError');
    const confirmPasswordError = document.getElementById('confirmPasswordError');

    let valid = true;

    // Clear previous
    [firstNameError, lastNameError, emailError, passwordError, confirmPasswordError].forEach((el) => {
      if (el) el.textContent = '';
    });

    if (!firstName.value.trim()) { if (firstNameError) firstNameError.textContent = 'First name is required.'; valid = false; }
    if (!lastName.value.trim()) { if (lastNameError) lastNameError.textContent = 'Last name is required.'; valid = false; }

    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailPattern.test(email.value)) { if (emailError) emailError.textContent = 'Enter a valid email address.'; valid = false; }

    if (password.value.length < 8) { if (passwordError) passwordError.textContent = 'Password must be at least 8 characters.'; valid = false; }
    if (password.value !== confirmPassword.value) { if (confirmPasswordError) confirmPasswordError.textContent = 'Passwords do not match.'; valid = false; }

    if (!valid) {
      e.preventDefault();
    }
  });
}

// Reveal on scroll animations
const revealItems = document.querySelectorAll('.reveal-on-scroll');
if (revealItems.length > 0) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  revealItems.forEach((el) => observer.observe(el));
}

// Smooth page transitions
document.addEventListener('DOMContentLoaded', () => {
  // Add loading class to body
  document.body.classList.add('loading');
  
  // Remove loading class after a short delay
  setTimeout(() => {
    document.body.classList.remove('loading');
  }, 100);
});

// Preload critical images
const preloadImages = () => {
  const criticalImages = [
    'images/jayden-001.jpg',
    'images/project1.svg',
    'images/project2.svg'
  ];
  
  criticalImages.forEach(src => {
    const img = new Image();
    img.src = src;
  });
};

// Call preload on page load
preloadImages();

// Add subtle hover effects to cards
document.addEventListener('DOMContentLoaded', () => {
  const cards = document.querySelectorAll('.highlight-card, .project-card, .experience-item');
  
  cards.forEach(card => {
    card.addEventListener('mouseenter', () => {
      card.style.transform = 'translateY(-4px)';
    });
    
    card.addEventListener('mouseleave', () => {
      card.style.transform = 'translateY(0)';
    });
  });
});

// Optimize scroll performance
let ticking = false;
const updateScrollEffects = () => {
  // Add any scroll-based effects here
  ticking = false;
};

window.addEventListener('scroll', () => {
  if (!ticking) {
    requestAnimationFrame(updateScrollEffects);
    ticking = true;
  }
});

// Slideshow functionality
document.addEventListener('DOMContentLoaded', () => {
  const slideshowContainer = document.querySelector('.slideshow-container');
  if (!slideshowContainer) return;

  const slides = document.querySelectorAll('.slide');
  const dots = document.querySelectorAll('.dot');
  const prevBtn = document.querySelector('.slideshow-btn.prev');
  const nextBtn = document.querySelector('.slideshow-btn.next');
  const playPauseBtn = document.querySelector('.play-pause-btn');
  
  let currentSlide = 0;
  let isPlaying = true;
  let slideInterval;

  // Initialize slideshow
  const showSlide = (index) => {
    slides.forEach((slide, i) => {
      slide.classList.toggle('active', i === index);
    });
    dots.forEach((dot, i) => {
      dot.classList.toggle('active', i === index);
    });
  };

  // Next slide
  const nextSlide = () => {
    currentSlide = (currentSlide + 1) % slides.length;
    showSlide(currentSlide);
  };

  // Previous slide
  const prevSlide = () => {
    currentSlide = (currentSlide - 1 + slides.length) % slides.length;
    showSlide(currentSlide);
  };

  // Start auto-play
  const startAutoPlay = () => {
    slideInterval = setInterval(nextSlide, 4000);
    isPlaying = true;
    playPauseBtn.classList.add('playing');
  };

  // Stop auto-play
  const stopAutoPlay = () => {
    clearInterval(slideInterval);
    isPlaying = false;
    playPauseBtn.classList.remove('playing');
  };

  // Event listeners
  if (nextBtn) nextBtn.addEventListener('click', nextSlide);
  if (prevBtn) prevBtn.addEventListener('click', prevSlide);
  
  if (playPauseBtn) {
    playPauseBtn.addEventListener('click', () => {
      if (isPlaying) {
        stopAutoPlay();
      } else {
        startAutoPlay();
      }
    });
  }

  // Dot navigation
  dots.forEach((dot, index) => {
    dot.addEventListener('click', () => {
      currentSlide = index;
      showSlide(currentSlide);
      if (isPlaying) {
        stopAutoPlay();
        startAutoPlay();
      }
    });
  });

  // Keyboard navigation
  document.addEventListener('keydown', (e) => {
    if (!slideshowContainer.contains(document.activeElement)) return;
    
    if (e.key === 'ArrowLeft') {
      prevSlide();
      if (isPlaying) {
        stopAutoPlay();
        startAutoPlay();
      }
    } else if (e.key === 'ArrowRight') {
      nextSlide();
      if (isPlaying) {
        stopAutoPlay();
        startAutoPlay();
      }
    } else if (e.key === ' ') {
      e.preventDefault();
      if (isPlaying) {
        stopAutoPlay();
      } else {
        startAutoPlay();
      }
    }
  });

  // Pause on hover
  slideshowContainer.addEventListener('mouseenter', stopAutoPlay);
  slideshowContainer.addEventListener('mouseleave', () => {
    if (playPauseBtn.classList.contains('playing')) {
      startAutoPlay();
    }
  });

  // Start auto-play
  startAutoPlay();
});

// Lightbox functionality
document.addEventListener('DOMContentLoaded', function() {
  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightbox-img');
  const lightboxClose = document.querySelector('.lightbox-close');
  const lightboxPrev = document.querySelector('.lightbox-prev');
  const lightboxNext = document.querySelector('.lightbox-next');
  const gridImages = document.querySelectorAll('.grid-container img');
  
  let currentImageIndex = 0;
  let images = [];

  // Initialize images array
  gridImages.forEach((img, index) => {
    images.push(img.src);
    img.addEventListener('click', () => openLightbox(index));
  });

  function openLightbox(index) {
    currentImageIndex = index;
    lightboxImg.src = images[currentImageIndex];
    lightbox.style.display = 'flex';
    document.body.style.overflow = 'hidden';
  }

  function closeLightbox() {
    lightbox.style.display = 'none';
    document.body.style.overflow = 'auto';
  }

  function showNextImage() {
    currentImageIndex = (currentImageIndex + 1) % images.length;
    lightboxImg.src = images[currentImageIndex];
  }

  function showPrevImage() {
    currentImageIndex = (currentImageIndex - 1 + images.length) % images.length;
    lightboxImg.src = images[currentImageIndex];
  }

  // Event listeners
  lightboxClose.addEventListener('click', closeLightbox);
  lightboxNext.addEventListener('click', (e) => {
    e.stopPropagation();
    showNextImage();
  });
  lightboxPrev.addEventListener('click', (e) => {
    e.stopPropagation();
    showPrevImage();
  });

  // Close on background click
  lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) {
      closeLightbox();
    }
  });

  // Keyboard navigation
  document.addEventListener('keydown', (e) => {
    if (lightbox.style.display === 'flex') {
      if (e.key === 'Escape') {
        closeLightbox();
      } else if (e.key === 'ArrowRight') {
        showNextImage();
      } else if (e.key === 'ArrowLeft') {
        showPrevImage();
      }
    }
  });
});


