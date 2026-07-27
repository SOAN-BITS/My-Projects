// Bootstrap's bundle.js handles the navbar collapse/toggle automatically
// (via data-bs-toggle="collapse" in the markup) — no extra JS needed for that.

const items = document.querySelectorAll('.reveal');
const io = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('in');
      io.unobserve(e.target);
    }
  });
}, { threshold: 0.12 });

items.forEach(i => io.observe(i));
