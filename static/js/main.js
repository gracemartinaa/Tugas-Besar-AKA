document.addEventListener("DOMContentLoaded", () => {
  // 1. Inisialisasi Lenis Smooth Scroll
  if (typeof Lenis !== "undefined") {
    const lenis = new Lenis({
      duration: 1.15,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      smoothWheel: true,
    });

    function raf(time) {
      lenis.raf(time);
      requestAnimationFrame(raf);
    }
    requestAnimationFrame(raf);

    if (typeof gsap !== "undefined" && typeof ScrollTrigger !== "undefined") {
      lenis.on("scroll", ScrollTrigger.update);
    }
  }

  // 2. Navbar scroll effect
  const navbar = document.querySelector(".navbar");
  if (navbar && !navbar.classList.contains("solid-nav")) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 30) navbar.classList.add("scrolled");
      else navbar.classList.remove("scrolled");
    });
  }

  // 3. GSAP + ScrollTrigger: Animasi judul muncul per-kata
  if (typeof gsap !== "undefined") {
    if (typeof ScrollTrigger !== "undefined") {
      gsap.registerPlugin(ScrollTrigger);
    }

    document.querySelectorAll(".split-title").forEach((el) => {
      const rawText = el.textContent.trim();
      const words = rawText.split(/\s+/);
      el.innerHTML = words
        .map(
          (word) =>
            `<span class="word-wrap"><span class="word-inner">${word}</span></span>`
        )
        .join(" ");

      const inners = el.querySelectorAll(".word-inner");
      gsap.fromTo(
        inners,
        { y: "110%", opacity: 0 },
        {
          y: "0%",
          opacity: 1,
          duration: 0.75,
          stagger: 0.06,
          ease: "power3.out",
          scrollTrigger: {
            trigger: el,
            start: "top 88%",
            once: true,
          },
        }
      );
    });
  }
});

// Helper: Animasi muncul per-destinasi menggunakan Motion / GSAP
function animateDestinationCards(containerSelector = ".dest-grid") {
  const cards = document.querySelectorAll(`${containerSelector} .dest-card`);
  if (!cards.length) return;

  if (window.Motion && typeof window.Motion.animate === "function") {
    cards.forEach((card, idx) => {
      window.Motion.animate(
        card,
        { opacity: [0, 1], y: [24, 0], scale: [0.97, 1] },
        {
          duration: 0.45,
          delay: Math.min(idx * 0.035, 0.65),
          easing: [0.22, 1, 0.36, 1],
        }
      );
    });
  } else if (typeof gsap !== "undefined") {
    gsap.fromTo(
      cards,
      { opacity: 0, y: 24 },
      { opacity: 1, y: 0, duration: 0.45, stagger: 0.035, ease: "power2.out" }
    );
  }
}

function formatRupiahRibu(ribu) {
  if (!ribu || ribu === 0) return "Gratis (Rp 0)";
  return `Rp ${(ribu * 1000).toLocaleString("id-ID")}`;
}

 
document.addEventListener("DOMContentLoaded", () => {
  const snowLayer = document.createElement("div");
  snowLayer.className = "snow-layer";
  document.body.appendChild(snowLayer);

  const jumlahSalju = 40;
  for (let i = 0; i < jumlahSalju; i++) {
    const flake = document.createElement("span");
    flake.className = "snowflake";

    const ukuran = (Math.random() * 3 + 2).toFixed(1); // 2px - 5px
    flake.style.width = `${ukuran}px`;
    flake.style.height = `${ukuran}px`;
    flake.style.left = `${Math.random() * 100}vw`;
    flake.style.opacity = (Math.random() * 0.45 + 0.25).toFixed(2);
    flake.style.animationDuration = `${(Math.random() * 8 + 7).toFixed(1)}s`;
    flake.style.animationDelay = `${(Math.random() * -12).toFixed(1)}s`;

    snowLayer.appendChild(flake);
  }
});
